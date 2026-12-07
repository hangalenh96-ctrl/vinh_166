import math


def giai(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                return "Phuong trinh vo so nghiem"
            return "Phuong trinh vo nghiem"
        return "Phuong trinh co 1 nghiem: x = {}".format(-c / b)

    d = b * b - 4 * a * c
    if d < 0:
        return "Phuong trinh vo nghiem thuc"
    if d == 0:
        return "Phuong trinh co nghiem kep: x = {}".format(-b / (2 * a))

    x1 = (-b + math.sqrt(d)) / (2 * a)
    x2 = (-b - math.sqrt(d)) / (2 * a)
    return "Phuong trinh co 2 nghiem: x1 = {}, x2 = {}".format(x1, x2)


def main():
    a = float(input("Nhap a: "))
    b = float(input("Nhap b: "))
    c = float(input("Nhap c: "))
    print(giai(a, b, c))


if __name__ == "__main__":
    main()
