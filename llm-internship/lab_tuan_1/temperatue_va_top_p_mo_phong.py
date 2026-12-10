import numpy as np

tokens = ["đẹp", "nắng", "lạnh", "buồn", "xanh"]
logits = np.array([3.0, 2.5, 2.0, 1.0, 0.2])

def softmax(z, T=1.0):
    z = z / T
    e = np.exp(z - z.max())  # trừ max để tránh tràn số
    return e / e.sum()

def sample(logits, T=1.0, top_p=1.0, rng=np.random.default_rng(0)):
    p = softmax(logits, T)
    order = np.argsort(p)[::-1]            # sắp xếp giảm dần
    cum = np.cumsum(p[order])
    keep = order[: np.searchsorted(cum, top_p) + 1]
    p_keep = p[keep] / p[keep].sum()       # chuẩn hóa lại
    return tokens[rng.choice(keep, p=p_keep)]

for T in [0.5, 1.0, 1.5]:
    print(T, dict(zip(tokens, softmax(logits, T).round(2))))
    print("  20 lần chọn:", [sample(logits, T, top_p=0.9) for _ in range(20)])