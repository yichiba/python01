import numpy as np
from PIL import Image


def ft_load(path: str) -> list:

    """Load an image and print its shape, returning RGB pixels as a list."""

    try:
        if not isinstance(path, str):
            raise TypeError("Path must be a String")

        with Image.open(path) as img:

            rgb_img = img.convert('RGB')
            img_arr = np.array(rgb_img)

    except (OSError, TypeError, ValueError)as error:
        print(f"Error : {error}")
        return None

    print(f"The shape of image is: {img_arr.shape}")
    print(img_arr)
    return img_arr


def main():
    print(ft_load("test\x00.jpg"))


if __name__ == "__main__":
    main()
