import numpy as np
from io import load_image, to_grayscale
from svd import compress

def test_load_image_shape():
    img = load_image("assets/image.png")
    assert img.ndim == 3 and img.shape[2] == 3

def test_to_grayscale_white():
    img = np.array([[[255, 255, 255]]], dtype=np.uint8)
    assert to_grayscale(img)[0, 0] == 255.0

def test_to_grayscale_red_channel():
    img = np.array([[[255, 0, 0]]], dtype=np.uint8)
    assert np.isclose(to_grayscale(img)[0, 0], 0.299 * 255)

def test_compress_shape(): 
    A = np.ones((10, 8))
    out = compress(A, k=3)
    assert out.shape == (10, 8)