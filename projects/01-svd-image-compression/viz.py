import numpy as np
import matplotlib.pyplot as plt
from svd import compress

def plot_comparison(
    original: np.ndarray,
    ks: list[int] = [5, 20, 50, 200],
    save_path: str = "outputs/comparison_k.png",
) -> None:
    """
    画 2×2 四宫格：原图 + 不同 k 的压缩结果。
    输入:
        original: shape=(H, W), 灰度矩阵
        ks: k 值
        save_path: 输出路径
    输出:
        None（保存图片到 save_path）
    约束:
        - 4 个子图：原图 | k=5 | k=20 | k=50 | k=200
          实际是 5 张？计划写 4 宫格 + 原图，常见布局是 2×2 只放 4 个 k，
          或 1×5 横排。按日程「4 宫格对比图」理解为：
          左上原图，其余三个 k，第四个 k 可放右下——
          更简单：1 行 5 列 [原图, k=5, k=20, k=50, k=200]
    """
    _, axes = plt.subplots(1, len(ks), figsize=(16, 5))
    for ax, k in zip(axes, ks):
        reconstructed = compress(original, k)
        ax.imshow(reconstructed, cmap='gray')
        ax.set_title(f'k = {k}')
        ax.axis('off')

    plt.tight_layout()
    plt.savefig(save_path, dpi=200)  # 保存对比图


def plot_energy_curve(
    ks: np.ndarray,
    ratios: np.ndarray,
    thresholds: list[float] = [0.90, 0.95, 0.99],
    save_path: str = "outputs/energy_curve.png",
) -> dict[float, int]:
    """
    画能量保留率曲线，并标注各阈值对应的最小 k。

    输入:
        ks, ratios: energy_ratio_curve 的返回值
        thresholds: 要标注的能量比例，如 90%/95%/99%
        save_path: 输出图片路径

    输出:
        k_at_threshold: dict，如 {0.9: 12, 0.95: 28, 0.99: 87}
                        表示「达到该能量比例所需的最小 k」

    找 k 的规则:
        对每个 threshold t，取最小的 k 使得 ratios[k-1] >= t
        （注意 ks 从 1 开始，ratios[i] 对应 k=ks[i]）
    """
    _, ax = plt.subplots()
    ax.plot(ks, ratios)

    k_at_threshold: dict[float, int] = {}
    for threshold in thresholds:
        for i, ratio in enumerate(ratios):
            if ratio >= threshold:
                k_at_threshold[threshold] = ks[i]
                break

    for threshold, k in k_at_threshold.items():
        ax.scatter(k, threshold, color='red', s=50, zorder=5)
        ax.axhline(threshold, color='gray', linestyle='--', alpha=0.3, linewidth=0.8)
        ax.axvline(k, color='gray', linestyle='--', alpha=0.3, linewidth=0.8)
        ax.annotate(
            f'k={k}, {threshold:.0%}',
            xy=(k, threshold),
            xytext=(8, 8),
            textcoords='offset points',
            fontsize=9,
        )
    
    ax.set_xlabel('k')
    ax.set_ylabel('energy ratio')
    ax.set_title('Energy Ratio Curve')
    ax.grid(True)
    plt.savefig(save_path, dpi=200)

    return k_at_threshold