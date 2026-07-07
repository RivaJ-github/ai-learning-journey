from io import load_image, to_grayscale
from svd import energy_ratio_curve
from viz import plot_energy_curve, plot_comparison

if __name__ == "__main__":
    img = load_image("assets/image.png")

    grayscale_img = to_grayscale(img)

    k_values = [5, 20, 50, 200]

    plot_comparison(grayscale_img, k_values, "outputs/comparison_k.png")

    ks, ratios = energy_ratio_curve(grayscale_img)
    plot_energy_curve(ks, ratios, save_path="outputs/energy_curve.png")
