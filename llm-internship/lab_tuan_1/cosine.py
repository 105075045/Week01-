import numpy as np

def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return a @ b / (np.linalg.norm(a) * np.linalg.norm (b))

meo, cho, oto = [0.90, 0.80], [0.85, 0.75], [-0.70, 0.10]
print(cosine(meo, cho))  
print(cosine(meo, oto))  