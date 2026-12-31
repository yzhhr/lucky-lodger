"""Compares the encoder and the checkpoint with tests/reference_states.json. Use the same file to check an encoder in another language.

The states are invented: random names and random numbers that together use every field, every prompt type and every action kind. None is a state of a real
game, and what the network says about them has no meaning; only the agreement counts. Per state:
observation   the fields of lucky.types.Observation; a missing field has its default
legal, ids    actions as [kind, name, index], and their action ids
inputs        the entries of the input row that are not 0: [index, value]
expect        logits (one per action), value, win, win_default, death_by_stage: the outputs of the ONNX file as they are; best = place of the highest logit"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from lucky.encode import action_id, batch, encode  # noqa: E402
from lucky.judge import OnnxNet  # noqa: E402
from lucky.spec import N_IN  # noqa: E402
from lucky.types import Action, Item, Observation, SymbolInstance  # noqa: E402

OUTPUTS = ("logits", "value", "win", "win_default", "death_by_stage")


def states():
    with open(os.path.join(HERE, "reference_states.json"), encoding="utf8") as f:
        return json.load(f)


def observation(d):
    d = dict(d)
    d["items"] = [Item(**i) for i in d.get("items", [])]
    d["instances"] = [SymbolInstance(**i) for i in d.get("instances", [])]
    return Observation(**d)


def test_encoder():
    for k, s in enumerate(states()):
        o, x = observation(s["observation"]), np.zeros(N_IN, np.float32)
        for i, v in s["inputs"]:
            x[i] = v
        y = encode(o)
        bad = np.flatnonzero(np.abs(x - y) > 1e-5)
        assert not len(bad), f"state {k}: inputs {bad[:10]}"
        assert [action_id(Action(*a), o.prompt) for a in s["legal"]] == s["ids"], f"state {k}: action ids"


def test_checkpoint():
    """one state at a time, and all in one batch: padding must not change anything"""
    S, net = states(), OnnxNet(os.path.join(HERE, "..", "checkpoint", "policy.onnx"), 1)
    rows, ids = [encode(observation(s["observation"])) for s in S], [s["ids"] for s in S]
    together = net(*batch(rows, ids), outputs=OUTPUTS)
    for k, s in enumerate(S):
        for out in ([t[0] for t in net(*batch(rows[k:k + 1], ids[k:k + 1]), outputs=OUTPUTS)], [t[k] for t in together]):
            for name, got in zip(OUTPUTS, out):
                want = np.array(s["expect"][name])
                got = got[:len(want)] if name == "logits" else got
                assert np.allclose(got, want, atol=2e-3, rtol=1e-4), f"state {k}, {name}: {got} instead of {want}"
            assert int(np.argmax(out[0][:len(s["ids"])])) == s["expect"]["best"], f"state {k}: another best action"


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
