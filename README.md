# BÀI TẬP THỰC HÀNH LINUX

## 1. Thông tin sinh viên

- Họ tên: Hạng A Vinh
- Mã sinh viên: 2400166
- Lớp: K4818 - CNTT1
- Học phần: Linux và lập trình mã nguồn mở

## 2. Môi trường thực hành

- Hệ điều hành: Ubuntu
- Phiên bản: 22.04 LTS (Ubuntu WSL2)
- Git version: 2.56.1

## 3. Các lệnh Linux đã sử dụng

| Lệnh | Chức năng |
| --- | --- |
| `mkdir -p BaiTapLinux_GitHub/{data,scripts,result}` | Tạo cấu trúc thư mục gồm data, scripts, result |
| `cat data/sinhvien.txt` | Hiển thị nội dung tệp sinh viên |
| `wc -l data/sinhvien.txt` | Đếm số dòng trong tệp |
| `grep SV03 data/sinhvien.txt` | Tìm sinh viên có mã SV03 |
| `sort data/sinhvien.txt` | Sắp xếp danh sách theo mã sinh viên |
| `cp data/sinhvien.txt data/sinhvien_backup.txt` | Sao chép tệp dự phòng |
| `ls -l data/sinhvien.txt` | Hiển thị thông tin quyền truy cập |
| `chmod 640 data/sinhvien.txt` | Thay đổi quyền tệp thành 640 |
| `ls -R` | Hiển thị cấu trúc thư mục |
| `bash scripts/thongke.sh` | Chạy shell script thống kê |
| `git init`, `git status`, `git add .`, `git commit`, `git log --oneline` | Khởi tạo và quản lý phiên bản |
| `git remote add`, `git push` | Kết nối và đẩy bài lên GitHub |

## 4. Kết quả thực hiện

- Kết quả tạo thư mục:

```
BaiTapLinux_GitHub/
|-- data/
|   |-- monhoc.txt
|   |-- sinhvien.txt
|   `-- sinhvien_backup.txt
|-- result/
|   `-- baocao.txt
`-- scripts/
    `-- thongke.sh
```

- Kết quả xử lý tệp: tệp `data/sinhvien.txt` có 5 sinh viên; `grep SV03` trả về `SV03 Le Chi C K4818-CNTT2`; danh sách sau `sort` xếp theo mã SV01 đến SV05; đã sao chép sang `data/sinhvien_backup.txt`.

- Kết quả chạy Shell Script (`bash scripts/thongke.sh`):

```
===== CHUONG TRINH THONG KE SINH VIEN =====
So luong sinh vien: 5
Danh sach sinh vien:
SV01 Nguyen Van A K4818-CNTT1
SV02 Tran Thi B K4818-CNTT1
SV03 Le Chi C K4818-CNTT2
SV04 Pham Dung D K4818-CNTT1
SV05 Hoang Giang E K4818-CNTT2
Hoan thanh! Ket qua duoc luu trong result/baocao.txt
```

- Kết quả phân quyền: sau `chmod 640 data/sinhvien.txt`, quyền của tệp là `-rw-r-----` (640).

## 5. Kết quả Git và GitHub

- Repository: BaiTapLinux_GitHub
- Số lượng commit: 2
- Đường dẫn GitHub: https://github.com/hangalenh96-ctrl/vinh_166 và https://github.com/hangalenh96-ctrl/vinh_2400166
