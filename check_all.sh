#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
for check in check_bounds cyclic audit_k13 bound15 k15 check_anchors15 check_recolor15 first_triple check_order5_free check_split15 check_mixed15 near_profiles15 check_third_model15; do
    echo "Running $check.py"
    python3 "$check.py"
done
python3 check_order7.py
python3 check_order7.py --anchors
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
c++ -O3 -std=c++17 order5.cpp -o "$work/order5"
"$work/order5"
c++ -O3 -std=c++17 near15.cpp -o "$work/near15"
"$work/near15"
python3 third_moment15.py "$work/near15"
python3 verify.py
