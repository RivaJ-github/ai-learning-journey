import numpy as np

def compress(matrix: np.ndarray, k: int) -> np.ndarray:
    """
    截断 SVD 压缩矩阵。
    输入:
        matrix: np.ndarray, shape=(H, W), dtype=float
                灰度图矩阵
        k: int, 保留的奇异值个数，1 <= k <= min(H, W)
    输出:
        reconstructed: np.ndarray, shape=(H, W), dtype=float
                       压缩后重构的矩阵
    数学:
        A = U @ diag(S) @ Vh          # np.linalg.svd 返回 U, S, Vh
        A_k = U[:, :k] @ diag(S[:k]) @ Vh[:k, :]
    约束:
        - 必须用 np.linalg.svd
        - k 超出范围时 raise ValueError
        - 不改变输入 matrix（用 copy 或新数组）
    """
    if k < 1 or k > min(matrix.shape):
        raise ValueError(f"k must be between 1 and {min(matrix.shape)}")
    
    U, S, Vh = np.linalg.svd(matrix)
    return U[:, :k] @ np.diag(S[:k]) @ Vh[:k, :]

def energy_ratio_curve(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    计算截断 SVD 的能量保留率曲线。

    输入:
        matrix: np.ndarray, shape=(H, W), dtype=float
                灰度图矩阵

    输出:
        ks:     np.ndarray, shape=(r,), dtype=int
                k 的取值，建议 k = 1, 2, ..., r
                其中 r = min(H, W)
        ratios: np.ndarray, shape=(r,), dtype=float
                每个 k 对应的能量保留率，范围 [0, 1]

    定义（必须用奇异值平方和）:
        S = np.linalg.svd(matrix, compute_uv=False)
        energy_ratio(k) = sum(S[:k]^2) / sum(S^2)

    约束:
        - 只做一次 svd，不要对每个 k 重复分解
        - ratios 单调递增，且 ratios[-1] 应接近 1.0
        - 不改变输入 matrix
    """
    S = np.linalg.svd(matrix, compute_uv=False)
    S_squared = S ** 2
    energy_ratio = np.cumsum(S_squared) / np.sum(S_squared)
    return (np.arange(1, len(energy_ratio) + 1), energy_ratio)

if __name__ == "__main__":
    print(energy_ratio_curve(np.array([[1,0,0],[0,1,0],[0,0,1]])))