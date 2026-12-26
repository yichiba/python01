

def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:

    """function that return the BMI coeficient based on weigth and heigth"""

    bmi: list[int | float] = []

    try:
        if not isinstance(height, list) or not isinstance(weight, list):
            raise TypeError("Must be Lists")

        if len(height) != len(weight):
            raise ValueError(" Must have the same length")

        for hei, wei in zip(height, weight):

            if (
                not isinstance(hei, int | float)
                or not isinstance(wei, int | float)
                or isinstance(hei, bool)
                or isinstance(wei, bool)
            ):
                raise TypeError("Must be float or Integers")

            if hei < 0 or wei < 0:
                raise ValueError("heigth and weight must be positive")

            if hei == 0:
                raise ZeroDivisionError("can't Be 0")
            bmi.append(wei / (hei * hei))

    except Exception as e:
        print(f"Error : {e}")
        return []

    return bmi


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:

    """applying a BMI limit and return a list (bolean)"""

    bmi_limit_applied = []

    try:
        if (
                not isinstance(bmi, list)
                or not isinstance(limit, int)
                or isinstance(limit, bool)):
            raise TypeError("Types not allowed")

        for num in bmi:

            if not isinstance(num, float | int) or isinstance(num, bool):
                raise TypeError("type not supported")

            bmi_limit_applied.append(num > limit)

    except Exception as e:
        print(f"exception caugth :{e}")
        return []

    return bmi_limit_applied


def main():

    """main function caontain all test requiered"""

    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
