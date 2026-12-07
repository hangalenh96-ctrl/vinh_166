#!/bin/bash
DIR="$(cd "$(dirname "$0")" && pwd)"
CSV="$DIR/../../khoahoc/khoahoc.csv"
if [ ! -f "$CSV" ]; then
  echo "Khong tim thay file: $CSV"
  exit 1
fi
count=$(awk -F',' 'NR > 1 && ($4 + 0) > 1000000 { n++ } END { print n + 0 }' "$CSV")
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
