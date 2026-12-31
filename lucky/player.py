"""The checkpoint as a player, in five tiers."""
import numpy as np

from . import rules
from .encode import softmax
from .env import Env
from .judge import Judge
from .search import Search, SearchConfig

TIERS = {                      # rules, search steps per tree (0 = no search)
    "live": (rules.live, 0),    # never looks ahead: for a game that cannot be copied
    "low": (rules.low, 0),
    "default": (rules.default, 0),
    "s400": (rules.default, 400),
    "s1600": (rules.default, 1600),
}


class Player:
    def __init__(self, net="checkpoint/policy.onnx", tier="default"):
        """net = path of an ONNX file, or a torch net"""
        make, sims = TIERS[tier]
        self.rules, self.judge = make(), Judge(net)
        self.search = Search(self.judge, SearchConfig(sims=sims)) if sims else None

    def env(self, sim):
        """wrap a simulator for this player; then env.reset(floor, seed)"""
        return Env(sim, self.rules, judge=self.judge)

    def pick(self, env):
        """-> (action to give to env.step, its probability, win probability); the last two are None if there is only one legal action"""
        x, legal, ids = env.inputs()
        if len(legal) == 1:
            return legal[0], None, None
        logits, _, _, win = self.judge.look([x], [ids])[0]
        p = softmax(logits)
        k = int(np.argmax(p))
        if self.search:
            k = self.search.choose(env, legal, p, win, k)
        k = env.refine(legal, k)
        return legal[k], p[k], win
