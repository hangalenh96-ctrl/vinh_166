#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
DATA="$DIR/../data/khoahoc.csv"
RESULT="$DIR/../result/ketqua_demhocphi.txt"
if [ ! -f "$DATA" ]; then
  echo "Khong tim thay file: $DATA"
  exit 1
fi
count=$(awk -F',' 'NR > 1 && ($4 + 0) > 1000000 { n++ } END { print n + 0 }' "$DATA")
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count" > "$RESULT"
