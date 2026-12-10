# import numpy as np
# np.random.seed(0)

# n_tokens, d = 4, 8
# Q = np.random.rand(n_tokens, d)      # 4 hàng × 8 cột
# K = np.random.rand(n_tokens, d)
# V = np.random.rand(n_tokens, d)

# def softmax(x):
#     e = 
#     return e / ???          # chia theo từng HÀNG

# def attention(Q, K, V):
#     scores = ???            # bước 2: độ khớp, ra (4, 4)
#     scores = ???            # bước 3: chia √d
#     weights = softmax(scores)
#     output = ???            # bước 5: trộn V, ra (4, 8)
#     return weights, output

# weights, output = attention(Q, K, V)
# print(weights.round(2))
# print("Tổng mỗi hàng:", ???)
# print("Đúng hết chưa:", np.allclose(???, 1))