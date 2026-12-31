"""Policy inference server: one process or thread that owns the net and answers batched requests of many actors.

Why a server: one game needs the net a few hundred times, one row at a time. One net copy per actor is slow; a server that joins the
rows waiting at that moment into one batch is much faster. Each actor thread plays many games at once and sends all their rows in one message.
"""
import threading
from multiprocessing.connection import wait

import torch

from .encode import batch


class Server(threading.Thread):
    """request: (list of input rows, list of legal-id lists); answer: (weights version, list of logits, values in reward units, win probabilities)"""

    def __init__(self, net, conns, device="cpu", max_rows=4096):
        super().__init__(daemon=True)
        self.net, self.conns, self.device, self.max_rows = net.to(device).eval(), list(conns), device, max_rows
        self.lock, self.version, self.stop = threading.Lock(), 0, False

    def publish(self, state, version):
        """new weights between two batches; every row records the version it was played with"""
        with self.lock:
            self.net.load_state_dict(state)
            self.version = version

    def run(self):
        while not self.stop and self.conns:
            todo, n = [], 0
            for c in wait(self.conns, timeout=0.2):
                try:
                    todo.append((c, c.recv()))
                    n += len(todo[-1][1][0])
                except (EOFError, OSError):
                    self.conns.remove(c)
                if n >= self.max_rows:
                    break
            if todo:
                self._answer(todo)

    @torch.no_grad()
    def _answer(self, todo):
        rows, legal = [x for _, m in todo for x in m[0]], [a for _, m in todo for a in m[1]]
        X, keys, acts = (torch.from_numpy(x).to(self.device) for x in batch(rows, legal))
        mult = torch.arange(acts.shape[1], device=self.device)[None] < torch.tensor([len(a) for a in legal], device=self.device)[:, None]
        with self.lock:
            lg, v, _, w = self.net(X, keys, acts, mult.float())
            ver = self.version
        lg, v, w = lg.float().cpu().numpy(), v.float().cpu().numpy() * 10.0, torch.sigmoid(w.float()).cpu().numpy()
        i = 0
        for c, (r, a) in todo:
            k = len(r)
            try:
                c.send((ver, [lg[i + j, :len(a[j])] for j in range(k)], v[i:i + k], w[i:i + k]))
            except OSError:
                self.conns.remove(c)
            i += k
