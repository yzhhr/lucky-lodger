"""The network as a judge of states, for play and for the rules and the search that look ahead. All values in reward units.

Runs an ONNX file with onnxruntime; torch is not needed. A torch net (lucky.net.Net) works too."""
import os
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from .encode import action_id, batch, encode
from .spec import VALUE_SCALE


def cores():
    return len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 1


class OnnxNet:
    """The rows of a batch are shared out to threads with one core each. For small batches this is faster than many cores on one batch."""

    def __init__(self, path, threads=None):
        """threads: default = up to 8 of the cores this process may use"""
        import onnxruntime as ort
        o = ort.SessionOptions()
        o.intra_op_num_threads = 1
        self.s = ort.InferenceSession(str(path), o, providers=["CPUExecutionProvider"])
        self.threads = threads or min(8, cores())
        self.pool = ThreadPoolExecutor(self.threads)

    def __call__(self, dense, token_keys, acts, outputs=("logits", "value", "q", "win")):
        def run(i):
            return self.s.run(list(outputs), dict(dense=dense[i:i + k], token_keys=token_keys[i:i + k], acts=acts[i:i + k]))

        n = len(dense)
        k = max(1, -(-n // self.threads))  # rows per thread
        if k >= n:
            return run(0)
        return [np.concatenate(p) for p in zip(*self.pool.map(run, range(0, n, k)))]


class TorchNet:
    def __init__(self, net):
        self.net = net.eval()

    def __call__(self, *inputs):
        import torch
        with torch.no_grad():
            return [t.float().numpy() for t in self.net(*(torch.from_numpy(x) for x in inputs))[:4]]


class Judge:
    def __init__(self, net, size=64):
        """net = path of an ONNX file, or a torch net"""
        self.net, self.size = OnnxNet(net) if isinstance(net, (str, bytes)) or hasattr(net, "__fspath__") else TorchNet(net), size

    def look(self, rows, ids):
        """encoded states and their legal action ids -> one (logits, value, q per action, win probability) per state"""
        out = []
        for i in range(0, len(rows), self.size):
            a = ids[i:i + self.size]
            lg, v, q, w = (t.astype(np.float64) for t in self.net(*batch(rows[i:i + self.size], a)))
            v, q, w = v * VALUE_SCALE, q * VALUE_SCALE, 1 / (1 + np.exp(-w))
            out += [(lg[j, :len(x)], v[j], q[j, :len(x)], w[j]) for j, x in enumerate(a)]
        return out

    def values(self, rows):
        """the value does not depend on the legal list"""
        return np.array([r[1] for r in self.look(rows, [[0]] * len(rows))])

    def best(self, o, legal):
        """index of the policy's favourite action"""
        return int(np.argmax(self.look([encode(o)], [[action_id(a, o.prompt) for a in legal]])[0][0]))
