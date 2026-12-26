import numpy as np


def slice_me(family: list, start: int, end: int) -> list:

    """Slice Mee"""
    try:
        if (
            not isinstance(family, list)
            or isinstance(start, bool) or not isinstance(start, int)
            or isinstance(end, bool) or not isinstance(end, int)
        ):
            raise TypeError("types Not allowed ")

        sliced_family = np.array(family)

        if sliced_family.ndim != 2:
            raise ValueError("family should be 2 dimension array")
        print(f"My shape is : {sliced_family.shape}")
        sliced_family = sliced_family[start: end]

        print(f"My new shape is :{sliced_family.shape}")
        return sliced_family.tolist()
    except Exception as e:
        print(f"Error: {e}")
        return []


def main():
    family = [[1.80, 78.4],
              [2.15, 102.7],
              [2.10, 98.5],
              [1.88, 75.2]]
    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))


if __name__ == "__main__":
    main()
