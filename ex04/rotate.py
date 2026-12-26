from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def ft_rotate(image: np.ndarray):

    # print(image)
    image = image[200:600, 300:700, 1:2]
    print(f"the shape of the image is {image.shape}")
    image = np.transpose(image)
    print(f"the shape of the image is {image.shape}")
    print(image)
    image = plt.imshow(image, cmap='gray')
    plt.show()
    return



def main():
    ft_rotate(ft_load("animal.jpeg"))


if __name__ == "__main__":
    main()

