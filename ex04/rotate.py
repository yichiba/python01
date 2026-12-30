from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def ft_transpose(matrix: list):
    """Transpose a square NumPy matrix in place.

    Args:
        matrix: A square, mutable matrix.

    Returns:
        The transposed matrix.
    """
    temp = 0

    for row in range(len(matrix)):
        col = 0
        for col in range(len(matrix[row])):
            if col == row:
                break
            temp = matrix[row, col]
            matrix[row][col] = matrix[col][row]
            matrix[col][row] = temp

    return matrix


def ft_rotate(image: np.ndarray):
    """Crop, transpose, and display the grayscale image region.

    Args:
        image: Image data loaded as a NumPy array.
    """
    try:
        image = image[3000:7000, 3000:7000, 1]
        print(f"the shape of the image is: {image.shape}")
        if image.shape[0] != image.shape[1]:
            raise ValueError("image should be square : Width == Hight")
        print(image)
        image = ft_transpose(image)
        print(f"New shape after Transpose: {image.shape}")
        print(image)
        plt.imshow(image, cmap='gray', vmin=0, vmax=255)
        plt.show()
    except Exception as e:
        print(f"Error : {e}")
    return image


def main():
    """Load the sample image and run the image transformation."""

    ft_rotate(ft_load("animal.jpeg"))


if __name__ == "__main__":
    main()
