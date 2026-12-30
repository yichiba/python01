import numpy as np
import matplotlib.pyplot as plt


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keep only the red channel of an image.

    Args:
        array: The source image as a NumPy array.

    Returns:
        A copy of the image containing only its red channel, while also
        displaying the result.
    """

    image = array.copy()

    image[:, :, 1:3] *= 1

    plt.imshow(image)
    plt.show()
    return image


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keep only the blue channel of an image.

    Args:
        array: The source image as a NumPy array.

    Returns:
        A copy of the image containing only its blue channel, while also
        displaying the result.
    """

    image = array.copy()

    image[:, :, 0:2] = 0

    plt.imshow(image)
    plt.show()
    return image


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keep only the green channel of an image.

    Args:
        array: The source image as a NumPy array.

    Returns:
        A copy of the image containing only its green channel, while also
        displaying the result.
    """

    image = array.copy()

    image[:, :, 0] -= image[:, :, 0]
    image[:, :, 2] -= image[:, :, 2]

    plt.imshow(image)
    plt.show()
    return image


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Invert the colors of an image.

    Args:
        array: The source image as a NumPy array.

    Returns:
        A copy with each RGB channel inverted, while also displaying the
        result.
    """

    image = array.copy()

    image = 255 - image[:, :, 0:3]

    plt.imshow(image)
    plt.show()
    return image


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Convert an image to grayscale.

    Args:
        array: The source image as a NumPy array.

    Returns:
        A copy converted to grayscale by averaging the RGB channels, while
        also displaying the result.
    """

    image = array.copy()

    grey = np.sum(image, axis=2) / 3

    image[:, :, 0] = grey
    image[:, :, 1] = grey
    image[:, :, 2] = grey

    plt.imshow(image)
    plt.show()
    return image
