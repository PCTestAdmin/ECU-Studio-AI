"""Small 1D convolutional network on raw bytes, NumPy only (1.22 development, not part of the scan).

Architecture: byte embedding (256 x E) -> conv k=5 (E -> C) -> ReLU -> dilated conv k=5, d=2 (C -> C) -> ReLU
-> global mean and max pooling (2C) -> dense (2C -> classes) -> softmax. With E=8, C=16, 5 classes: 4,229 weights.

Training: Adam, mini batches, cross entropy, fixed seed; CPU only, no GPU or deep-learning package needed.
Storage: plain JSON (shapes checked on load, finite values, size limit) - no pickle, no code in the model file.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

FORMAT = 'ecu-studio-tiny-cnn/1'
MAX_BYTES = 2 * 1024 * 1024


def _im2col(x: np.ndarray, k: int, d: int) -> np.ndarray:
    """x [B, L, C] -> patches [B, L', k*C] (valid convolution with dilation d)."""
    b, length, c = x.shape
    out = length - d * (k - 1)
    idx = np.arange(out)[:, None] + d * np.arange(k)[None, :]
    return x[:, idx, :].reshape(b, out, k * c)


def _col2im(g: np.ndarray, shape, k: int, d: int) -> np.ndarray:
    b, length, c = shape
    out = length - d * (k - 1)
    g = g.reshape(b, out, k, c)
    dx = np.zeros(shape)
    for j in range(k):
        dx[:, j * d:j * d + out, :] += g[:, :, j, :]
    return dx


class TinyCNN:
    def __init__(self, classes: int, embed: int = 8, channels: int = 16, k: int = 5, seed: int = 0):
        rng = np.random.default_rng(seed)
        self.k, self.classes = k, classes
        self.p = {
            'E': rng.normal(0, .5, (256, embed)),
            'W1': rng.normal(0, np.sqrt(2 / (k * embed)), (k * embed, channels)), 'b1': np.zeros(channels),
            'W2': rng.normal(0, np.sqrt(2 / (k * channels)), (k * channels, channels)), 'b2': np.zeros(channels),
            'W3': rng.normal(0, np.sqrt(1 / (2 * channels)), (2 * channels, classes)), 'b3': np.zeros(classes)}

    @property
    def parameters(self) -> int:
        return int(sum(v.size for v in self.p.values()))

    def _forward(self, x: np.ndarray):
        p, k = self.p, self.k
        e = p['E'][x]                                          # [B, L, E]
        c1 = _im2col(e, k, 1)
        h1 = np.maximum(c1 @ p['W1'] + p['b1'], 0)
        c2 = _im2col(h1, k, 2)
        h2 = np.maximum(c2 @ p['W2'] + p['b2'], 0)
        pooled = np.concatenate([h2.mean(axis=1), h2.max(axis=1)], axis=1)
        logits = pooled @ p['W3'] + p['b3']
        return logits, (x, e, c1, h1, c2, h2, pooled)

    def predict_proba(self, x: np.ndarray, batch: int = 512) -> np.ndarray:
        out = []
        for i in range(0, len(x), batch):
            logits, _ = self._forward(np.asarray(x[i:i + batch], dtype=np.int64))
            z = np.exp(logits - logits.max(axis=1, keepdims=True))
            out.append(z / z.sum(axis=1, keepdims=True))
        return np.vstack(out) if out else np.zeros((0, self.classes))

    def fit(self, x: np.ndarray, y: np.ndarray, *, epochs: int = 6, batch: int = 64, lr: float = 3e-3,
            seed: int = 0, class_weight: np.ndarray | None = None) -> 'TinyCNN':
        rng = np.random.default_rng(seed)
        x = np.asarray(x, dtype=np.int64)
        y = np.asarray(y, dtype=np.int64)
        w = np.ones(self.classes) if class_weight is None else np.asarray(class_weight, dtype=float)
        m = {n: np.zeros_like(v) for n, v in self.p.items()}
        v2 = {n: np.zeros_like(v) for n, v in self.p.items()}
        step = 0
        for _ in range(epochs):
            order = rng.permutation(len(x))
            for i in range(0, len(x), batch):
                idx = order[i:i + batch]
                grads = self._backward(x[idx], y[idx], w)
                step += 1
                for n, g in grads.items():
                    m[n] = .9 * m[n] + .1 * g
                    v2[n] = .999 * v2[n] + .001 * g * g
                    self.p[n] -= lr * (m[n] / (1 - .9 ** step)) / (np.sqrt(v2[n] / (1 - .999 ** step)) + 1e-8)
        return self

    def _backward(self, x, y, w) -> dict:
        p, k = self.p, self.k
        logits, (x, e, c1, h1, c2, h2, pooled) = self._forward(x)
        z = np.exp(logits - logits.max(axis=1, keepdims=True))
        prob = z / z.sum(axis=1, keepdims=True)
        sw = w[y] / w[y].sum()
        g_logits = prob.copy()
        g_logits[np.arange(len(y)), y] -= 1
        g_logits *= sw[:, None]
        grads = {'W3': pooled.T @ g_logits, 'b3': g_logits.sum(axis=0)}
        g_pool = g_logits @ p['W3'].T
        ch = h2.shape[2]
        g_h2 = np.repeat(g_pool[:, None, :ch] / h2.shape[1], h2.shape[1], axis=1)
        arg = h2.argmax(axis=1)
        g_h2[np.arange(len(y))[:, None], arg, np.arange(ch)[None, :]] += g_pool[:, ch:]
        g_h2 *= h2 > 0
        grads['W2'] = c2.reshape(-1, c2.shape[2]).T @ g_h2.reshape(-1, ch)
        grads['b2'] = g_h2.sum(axis=(0, 1))
        g_h1 = _col2im(g_h2 @ p['W2'].T, h1.shape, k, 2) * (h1 > 0)
        grads['W1'] = c1.reshape(-1, c1.shape[2]).T @ g_h1.reshape(-1, g_h1.shape[2])
        grads['b1'] = g_h1.sum(axis=(0, 1))
        g_e = _col2im(g_h1 @ p['W1'].T, e.shape, k, 1)
        g_emb = np.zeros_like(p['E'])
        np.add.at(g_emb, x.ravel(), g_e.reshape(-1, e.shape[2]))
        grads['E'] = g_emb
        return grads

    # ------------------------------------------------------------ safe storage

    def to_json(self) -> dict:
        return {'format': FORMAT, 'k': self.k, 'classes': self.classes,
                'params': {n: v.tolist() for n, v in self.p.items()}}

    def save(self, path) -> None:
        Path(path).write_text(json.dumps(self.to_json(), allow_nan=False), encoding='utf-8')

    @classmethod
    def load(cls, path) -> 'TinyCNN':
        path = Path(path)
        if path.stat().st_size > MAX_BYTES:
            raise ValueError('model file too large')
        d = json.loads(path.read_text(encoding='utf-8'))
        if d.get('format') != FORMAT or not isinstance(d.get('k'), int) or not 1 <= d['k'] <= 9:
            raise ValueError('unknown model format')
        p = {n: np.asarray(v, dtype=float) for n, v in d['params'].items()}
        if set(p) != {'E', 'W1', 'b1', 'W2', 'b2', 'W3', 'b3'} or not all(np.isfinite(v).all() for v in p.values()):
            raise ValueError('damaged parameters')
        embed, channels, classes, k = p['E'].shape[1], p['b1'].size, d['classes'], d['k']
        shapes = {'E': (256, embed), 'W1': (k * embed, channels), 'b1': (channels,), 'W2': (k * channels, channels),
                  'b2': (channels,), 'W3': (2 * channels, classes), 'b3': (classes,)}
        if any(p[n].shape != s for n, s in shapes.items()):
            raise ValueError('wrong parameter shapes')
        obj = cls(classes, embed, channels, k)
        obj.p = p
        return obj
