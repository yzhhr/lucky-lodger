"""Tree search for the few decisions where the network is unsure. Needs the interface of lucky/sim.py and the network, nothing else.

PUCT with sampled outcomes: an action leads to several possible next states, and a new one is drawn while fewer than sqrt(visits + 1) were drawn.
The network gives the prior and the values; there are no playouts. Several independent trees vote with their visits.

It is fair: every tree draws its chance from a private stream, so it averages over what could happen and never sees what will happen. This needs
property 2 of lucky/sim.py: nothing random may be decided earlier and stored in the state.
"""
import math
from dataclasses import dataclass

import numpy as np

from .encode import softmax
from .env import streams


@dataclass
class SearchConfig:
    sims: int = 400              # steps per tree
    trees: int = 8
    win_min: float = 0.30        # search only if the network's win probability is between these ...
    win_max: float = 0.95
    sure: float = 0.98           # ... and its favourite action has a lower probability than this
    prior_min: float = 0.01      # never switch to an action the policy gives less than this
    c_puct: float = 1.25
    min_total: int = 800         # keep the policy's choice if the trees made fewer steps than this in all


class Node:
    def __init__(self, env, legal, seed):
        self.env, self.legal, self.seed, self.visits = env, legal, seed, 0
        self.n, self.w = np.zeros(len(legal)), np.zeros(len(legal))  # visits and summed returns per action
        self.draws = [0] * len(legal)
        self.children = [{} for _ in legal]  # per action: state -> [node, times drawn, reward]


def state_key(env):
    """equal keys = the same visible state with the same limits left. The state of the single symbols (`instances`) is not compared: two results of one
    action that differ only there share a node"""
    o = env.o
    return (env.free, o.floor, o.coins, o.rent_due, o.spins_left, o.rents_paid, o.rents_total, o.spins, o.reroll_tokens, o.removal_tokens, o.essence_tokens,
            o.boss_fight, o.boss_hp, o.boss_max_hp, o.prompt, tuple(o.fine_print), tuple(o.options), tuple(o.symbols.items()), tuple(map(tuple, o.board)),
            tuple((i.name, i.count, i.saved_value, i.disabled) for i in o.items))


class Tree:
    """`grow` is a generator: it yields (row, ids) whenever it needs the network and is sent (logits, value, q, win)"""

    def __init__(self, env, legal, cfg, rng):
        self.cfg, self.rng, self.lo, self.hi, self.cost = cfg, rng, math.inf, -math.inf, 0
        self.first = env, legal

    def chance(self, node, action):
        """(chance, private) streams for one step. A removal has no luck in it, so it always gets the node's own seed and leads to one child"""
        return streams(node.seed if action.kind == "remove" and not node.env.o.prompt else int(self.rng.integers(1 << 62)))

    def note(self, q):
        self.lo, self.hi = min(self.lo, q), max(self.hi, q)

    def norm(self, q):
        """to 0..1; every q was noted before, so nothing lies outside"""
        return (q - self.lo) / (self.hi - self.lo) if self.hi > self.lo else np.full_like(q, 0.5)

    def expand(self, env, legal=None):
        node = Node(env, [], int(self.rng.integers(1 << 62)))
        node.value = 0.0
        if env.done():
            return node
        x, own, ids = env.inputs()
        if legal is not None:
            assert own == legal
        node.__init__(env, own, node.seed)
        logits, node.value, node.q, _ = yield x, ids
        node.prior = softmax(np.asarray(logits, np.float64))
        node.mean = np.array(node.q, np.float64)  # mean return per action; before the first visit the network's estimate
        self.note(node.mean.min())
        self.note(node.mean.max())
        return node

    def grow(self):
        env, legal = self.first
        root = self.root = yield from self.expand(env.branch(env.sim.clone()), legal)
        for s in range(self.cfg.sims):
            if s >= 8 and s + self.cost >= self.cfg.sims:  # prompts answered by a coin rule are slow and count as several steps
                break
            yield from self.simulate(root)

    def simulate(self, node):
        path = []
        while True:
            if not node.legal:
                leaf = 0.0
                break
            a = int((self.norm(node.mean) + self.cfg.c_puct * node.prior * math.sqrt(max(node.visits, 1)) / (1 + node.n)).argmax())
            if node.n[a] == 0:  # first visit: the network's own estimate of the action, no simulator step
                path.append((node, a, 0.0))
                leaf = node.q[a]
                break
            kids = node.children[a]
            if node.draws[a] < math.ceil(math.sqrt(node.n[a] + 1)):
                e = node.env.branch(node.env.sim.clone(), self.chance(node, node.legal[a]))
                r = e.play(node.legal[a]) + (20.0 if e.won() else 0.0)
                self.cost += e.cost
                node.draws[a] += 1
                key = state_key(e)
                if key in kids:
                    kids[key][1] += 1
                    path.append((node, a, kids[key][2]))
                    node = kids[key][0]
                    continue
                child = yield from self.expand(e)
                kids[key] = [child, 1, r]
                child.visits += 1
                path.append((node, a, r))
                leaf = child.value
                break
            pick = int(self.rng.integers(sum(k[1] for k in kids.values())))
            for child, count, r in kids.values():
                if pick < count:
                    break
                pick -= count
            path.append((node, a, r))
            node = child
        for node, a, r in reversed(path):
            leaf += r
            node.visits += 1
            node.n[a] += 1
            node.w[a] += leaf
            node.mean[a] = node.w[a] / node.n[a]
            self.note(node.mean[a])


def grow_all(trees, judge):
    """run the trees side by side, so that the network gets one batch per round"""
    runs, ask = [t.grow() for t in trees], {}
    for i, g in enumerate(runs):
        ask[i] = next(g)
    while ask:
        ix = list(ask)
        for i, r in zip(ix, judge.look([ask[i][0] for i in ix], [ask[i][1] for i in ix])):
            try:
                ask[i] = runs[i].send(r)
            except StopIteration:
                del ask[i]


class Search:
    def __init__(self, judge, cfg=None):
        self.judge, self.cfg, self.searched, self.changed = judge, cfg or SearchConfig(), 0, 0

    def wants(self, prior, win):
        return len(prior) > 1 and self.cfg.win_min < win < self.cfg.win_max and max(prior) < self.cfg.sure

    def visits(self, env, legal):
        trees = [Tree(env, legal, self.cfg, np.random.default_rng(int(s))) for s in env.private.integers(1 << 62, size=self.cfg.trees)]
        grow_all(trees, self.judge)
        return sum(t.root.n for t in trees)

    def choose(self, env, legal, prior, win, k):
        """-> the action to play; `k` = the policy's choice"""
        if not self.wants(prior, win):
            return k
        n = self.visits(env, legal)
        self.searched += 1
        if n.sum() < self.cfg.min_total:
            return k
        b = max((i for i in range(len(legal)) if i == k or prior[i] >= self.cfg.prior_min), key=lambda i: (n[i], i))
        if legal[b].name == "reroll_pay":
            return k
        self.changed += b != k
        return b
