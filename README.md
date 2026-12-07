# Bai tap thuc hanh Ubuntu, Shell va Python - De 1

Bai thuc hanh mon: Linux va lap trinh ma nguon mo.

## Thong tin sinh vien

- Ho ten: Hang A Vinh
- Ma sinh vien: 2400166
- Lop: K4818 - CNTT1

## Cau truc thu muc

```
vinh_2400166/
|-- khoahoc/
|   |-- KH1/
|   |-- KH2/
|   |-- cuoikhoa.csv
|   |-- hocphi.csv
|   |-- khoahoc.csv
|   |-- khoahoc1.csv
|   `-- khoahoc2.csv
`-- Ngonngu/
    |-- python/
    |   `-- ptbac2.py
    `-- shell/
        `-- demhocphi.sh
```

Ngoai ra repo con co `README.md`, `LICENSE` va `.gitignore`.

## Cau 1 - Cay thu muc

```bash
mkdir -p ~/vinh_2400166/khoahoc/KH1 ~/vinh_2400166/khoahoc/KH2
mkdir -p ~/vinh_2400166/Ngonngu/shell ~/vinh_2400166/Ngonngu/python
```

## Chuc nang

- Cau 2: tao `khoahoc/khoahoc.csv` voi cac truong Ma khoa hoc, Ten khoa hoc, So buoi, Hoc phi.
  - `khoahoc/hocphi.csv`: lay cot Ten khoa hoc va Hoc phi.
  - `khoahoc/cuoikhoa.csv`: lay 3 dong cuoi cua khoahoc.csv.
- Cau 3: noi `khoahoc/khoahoc1.csv` vao `khoahoc/khoahoc.csv` thanh `khoahoc/khoahoc2.csv`.
- Cau 4: `Ngonngu/shell/demhocphi.sh` dem so khoa hoc co hoc phi > 1.000.000 VND.
- Cau 5: `Ngonngu/python/ptbac2.py` nhap a, b, c va giai phuong trinh bac 2 ax^2 + bx + c = 0.

## Cach chay

Tu thu muc goc du an:

```bash
bash Ngonngu/shell/demhocphi.sh
python3 Ngonngu/python/ptbac2.py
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

Repository: https://github.com/hangalenh96-ctrl/vinh_166
