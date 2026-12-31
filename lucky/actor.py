"""Actor: plays many games at once with sampled actions and writes whole games.

One row per decision with more than one legal action: inputs, legal ids, chosen entry, its log-probability, the weights version, and the rewards up
to the next row. Forced moves are no rows; their rewards go to the row before.
"""
from dataclasses import dataclass

import numpy as np

from .encode import softmax
from .env import Env


@dataclass
class ActorConfig:
    games: int = 32              # games played side by side
    floor: int = 20
    hard_replay: float = 0.5     # share of new games that restart from a state of a lost game
    replay_win_min: float = 0.6  # only states that looked good are worth it: the loss was avoidable or bad luck
    replay_per_loss: int = 2
    replay_uses: int = 4         # forks per stored state
    pool: int = 4096
    stop_win: float = 0.99       # stop a fresh game at this win probability ...
    stop_keep: float = 0.1       # ... except for this share, which is played out so that the win head stays honest


class Game:
    def __init__(self, env, cfg, rng, fresh):
        self.env, self.fresh, self.rows, self.starts, self.level = env, fresh, [], [], -1
        self.play_out = not fresh or rng.random() < cfg.stop_keep
        self.boot, self.label = None, None

    def advance(self):
        """play forced moves; -> (x, ids) at the next real decision, or None at the end"""
        while not self.env.done():
            x, self.legal, ids = self.env.inputs()
            if len(self.legal) > 1:
                return x, ids
            self._credit(self.env.step(self.legal[0]))
        return None

    def _credit(self, r):
        if self.rows:
            self.rows[-1]["shaped"] += r[0]
            self.rows[-1]["win"] += r[1]

    def act(self, x, ids, ver, logits, value, win, cfg, rng):
        """sample and step; True if the game is stopped early instead"""
        if not self.play_out and self.rows and win >= cfg.stop_win:
            self.boot, self.label = float(value), float(win)  # the value of this state stands in for the rest of the game
            return True
        if self.env.o.rents_paid > self.level:  # first decision after each rent: a possible restart point
            self.level = self.env.o.rents_paid
            self.starts.append((float(win), self.env.fork(int(rng.integers(1 << 62)))))
        p = softmax(logits.astype(np.float64))
        k = int(rng.choice(len(p), p=p))
        self.rows.append(dict(x=x, ids=np.asarray(ids), k=k, logp=float(np.log(p[k])), ver=ver, shaped=0.0, win=0.0))
        self._credit(self.env.step(self.legal[k]))
        return False

    def finish(self):
        won = self.env.won()
        return dict(rows=self.rows, boot=self.boot, win_label=self.label if self.label is not None else float(won), won=won, fresh=self.fresh, stopped=self.label is not None)


def play(conn, out, sim_factory, cfg, seed, rules=None):
    """runs until the server or the queue goes away"""
    rng, pool = np.random.default_rng(seed), []

    def new():
        if pool and rng.random() < cfg.hard_replay:
            i = int(rng.integers(len(pool)))
            env, uses = pool[i]
            if uses <= 1:
                pool.pop(i)
            else:
                pool[i] = (env, uses - 1)
            return Game(env.fork(int(rng.integers(1 << 62))), cfg, rng, False)
        env = Env(sim_factory(), rules)
        env.reset(cfg.floor, int(rng.integers(1 << 62)))
        return Game(env, cfg, rng, True)

    games = [new() for _ in range(cfg.games)]
    ask = [None] * cfg.games
    try:
        while True:
            for i in range(cfg.games):
                while ask[i] is None:
                    ask[i] = games[i].advance()
                    if ask[i] is None:
                        g = games[i]
                        if g.rows:
                            out.put(g.finish())
                        if g.fresh and not g.env.won():
                            good = [e for w, e in g.starts if w >= cfg.replay_win_min]
                            for j in rng.permutation(len(good))[:cfg.replay_per_loss]:
                                pool.append((good[j], cfg.replay_uses))
                            del pool[:-cfg.pool]
                        games[i] = new()
            conn.send(([a[0] for a in ask], [a[1] for a in ask]))
            ver, lg, v, w = conn.recv()
            for i in range(cfg.games):
                if games[i].act(*ask[i], ver, lg[i], v[i], w[i], cfg, rng):
                    out.put(games[i].finish())
                    games[i] = new()
                ask[i] = None
    except (EOFError, BrokenPipeError, ConnectionResetError, KeyboardInterrupt):
        pass
