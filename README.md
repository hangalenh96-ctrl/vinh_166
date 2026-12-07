# Bai tap thuc hanh Ubuntu, Shell va Python - De 1

Bai thuc hanh mon: Linux va lap trinh ma nguon mo.

## Thong tin sinh vien

- Ho ten: Hang A Vinh
- Ma sinh vien: 2400166
- Lop: K4818 - CNTT1

## Cau truc du an

```
vinh_166/
|-- data/
|   |-- khoahoc.csv
|   `-- khoahoc1.csv
|-- result/
|   |-- cuoikhoa.csv
|   |-- hocphi.csv
|   |-- khoahoc2.csv
|   `-- ketqua_demhocphi.txt
|-- src/
|   |-- demhocphi.sh
|   `-- ptbac2.py
|-- tests/
|   `-- test_ptbac2.py
|-- README.md
|-- LICENSE
`-- .gitignore
```

## Cau 1 - Cay thu muc

```bash
mkdir -p ~/vinh_2400166/khoahoc/KH1 ~/vinh_2400166/khoahoc/KH2
mkdir -p ~/vinh_2400166/Ngonngu/shell ~/vinh_2400166/Ngonngu/python
```

## Chuc nang

- Cau 2: tao `data/khoahoc.csv` voi cac truong Ma khoa hoc, Ten khoa hoc, So buoi, Hoc phi.
  - `result/hocphi.csv`: lay cot Ten khoa hoc va Hoc phi.
  - `result/cuoikhoa.csv`: lay 3 dong cuoi cua khoahoc.csv.
- Cau 3: noi `data/khoahoc1.csv` vao `data/khoahoc.csv` thanh `result/khoahoc2.csv`.
- Cau 4: `src/demhocphi.sh` dem so khoa hoc co hoc phi > 1.000.000 VND va luu ket qua vao `result/ketqua_demhocphi.txt`.
- Cau 5: `src/ptbac2.py` nhap a, b, c va giai phuong trinh bac 2 ax^2 + bx + c = 0.

## Cach chay

Tu thu muc goc du an:

```bash
bash src/demhocphi.sh
python3 src/ptbac2.py
python3 tests/test_ptbac2.py
```

## Lenh Git da su dung

```bash
git init
git status
git add .
git commit -m "Them bai thuc hanh De 1"
git log --oneline
git push -u origin main
```

## Ket qua chay chuong trinh

```
So khoa hoc co hoc phi > 1.000.000 VND: 4
```

```
Nhap a: 1
Nhap b: -3
Nhap c: 2
Phuong trinh co 2 nghiem: x1 = 2.0, x2 = 1.0
```

Noi dung dem hoc phi cung duoc luu trong `result/ketqua_demhocphi.txt`.
Kiem tra: `python3 tests/test_ptbac2.py` -> `All tests passed!`

Repository: https://github.com/hangalenh96-ctrl/vinh_166
