import numpy as np
from PIL import Image

def load_image(path: str) -> np.ndarray:
    """
    读取图片，返回 RGB 数组。
    输入:
        path: 图片路径（str）
    输出:
        img: np.ndarray, dtype=uint8, shape=(H, W, 3)
             三个通道依次为 R, G, B
    """
    img: Image.Image = Image.open(path)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    return np.array(img)

def to_grayscale(img: np.ndarray) -> np.ndarray:
    """
    RGB → 灰度。
    输入:
        img: np.ndarray, shape=(H, W, 3), dtype=uint8 或 float
    输出:
        gray: np.ndarray, shape=(H, W), dtype=float64
              像素值范围 [0, 255]
    公式（必须用，不准 PIL.convert）:
        Y = 0.299*R + 0.587*G + 0.114*B
    约束:
        - 输入必须是 3 通道
        - 返回 2D，不是 (H, W, 1)
    """
    return np.einsum('ijk,k->ij', img, [0.299, 0.587, 0.114])


