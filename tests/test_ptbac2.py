import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ptbac2 import giai


def test_giai():
    assert giai(1, -3, 2) == "Phuong trinh co 2 nghiem: x1 = 2.0, x2 = 1.0"
    assert giai(1, 2, 1) == "Phuong trinh co nghiem kep: x = -1.0"
    assert giai(1, 1, 1) == "Phuong trinh vo nghiem thuc"
    assert giai(0, 2, 4) == "Phuong trinh co 1 nghiem: x = -2.0"
    assert giai(0, 0, 0) == "Phuong trinh vo so nghiem"
    assert giai(0, 0, 5) == "Phuong trinh vo nghiem"


if __name__ == "__main__":
    test_giai()
    print("All tests passed!")
