#!/bin/bash
DATA="data/sinhvien.txt"
RESULT="result/baocao.txt"

echo "===== CHUONG TRINH THONG KE SINH VIEN ====="

if [ ! -f "$DATA" ]; then
  echo "Khong tim thay file: $DATA"
  exit 1
fi

so_luong=$(wc -l < "$DATA")
echo "So luong sinh vien: $so_luong"
echo "Danh sach sinh vien:"
cat "$DATA"

{
  echo "===== BAO CAO THONG KE SINH VIEN ====="
  echo "So luong sinh vien: $so_luong"
  echo "Danh sach sinh vien:"
  cat "$DATA"
} > "$RESULT"

echo "Hoan thanh! Ket qua duoc luu trong $RESULT"
