from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def ft_zoom(image: np.ndarray, y0: int, y1: int, x0: int, x1: int):
    """Crop an image and display it as a greyscale image.

    Uses NumPy slicing to select the red channel from the requested
    rectangle and Matplotlib to display the resulting crop.

    Args:
        image: The source image as a NumPy array.
        y0: The starting row of the crop (inclusive).
        y1: The ending row of the crop (exclusive).
        x0: The starting column of the crop (inclusive).
        x1: The ending column of the crop (exclusive).
    """
    try:
        if (
            not isinstance(x0, int) or not isinstance(x1, int)
            or not isinstance(y0, int) or not isinstance(y1, int)
            or isinstance(x0, bool) or isinstance(x1, bool)
            or isinstance(y0, bool) or isinstance(y1, bool)
        ):
            raise TypeError("Coordinnates should be Integers")

        if (
            y0 < 0 or y1 > image.shape[0] or x0 < 0
            or x1 > image.shape[1] or y0 >= y1 or x0 >= x1
        ):
            raise ValueError(
                f"Invalid crop coordinates: expected 0 <= y0 < y1 <= "
                f"{image.shape[0]} and 0 <= x0 < x1 <= {image.shape[1]}"
            )
        print(image)
        cropped_img = image[y0:y1, x0:x1, 0:1]

        print("New shape after slicing:", cropped_img.shape)
        print(cropped_img)

        plt.imshow(cropped_img, cmap='gray', vmin=0, vmax=255)
        plt.title("animal.jpeg")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")
        return


def main():
    """Load the image and display a zoomed, greyscale crop."""

    img = ft_load("animal.jpeg")
    if img is None:
        return None
    ft_zoom(img, 150, 550, 350, 750)


if __name__ == "__main__":
    main()
