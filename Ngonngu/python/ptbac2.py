import math


def giai_ptbac2(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                print("Phuong trinh vo so nghiem")
            else:
                print("Phuong trinh vo nghiem")
        else:
            print("Phuong trinh co 1 nghiem: x =", -c / b)
        return

    d = b * b - 4 * a * c
    if d < 0:
        print("Phuong trinh vo nghiem thuc")
    elif d == 0:
        print("Phuong trinh co nghiem kep: x =", -b / (2 * a))
    else:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print("Phuong trinh co 2 nghiem:")
        print("x1 =", x1)
        print("x2 =", x2)


a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))
giai_ptbac2(a, b, c)
