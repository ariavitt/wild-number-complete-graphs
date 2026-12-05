#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
for check in check_bounds cyclic audit_k13 bound15 k15 check_anchors15 check_recolor15 first_triple check_order5_free check_split15 check_mixed15 near_profiles15 check_stuck15 check_third_model15 check_steiner15_catalog check_steiner_hexagon15 check_steiner_leaves15 check_steiner_exterior15; do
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
python3 joint_moment15.py "$work/near15"
c++ -O3 -std=c++17 swap15.cpp -o "$work/swap15"
python3 check_swap15.py "$work/swap15"
c++ -O3 -std=c++17 steiner_distance15.cpp -o "$work/steiner_distance15"
"$work/steiner_distance15" steiner15-systems.txt
python3 check_steiner_fourteen15.py "$work/redraw14.txt"
"$work/steiner_distance15" steiner15-systems.txt "$work/redraw14.txt"
python3 check_steiner_fifteen15.py "$work/redraw15.txt"
"$work/steiner_distance15" steiner15-systems.txt "$work/redraw15.txt"
python3 check_steiner_sixcycle15.py "$work/sixcycle15.txt"
c++ -O3 -std=c++17 steiner_exteriors15.cpp -o "$work/steiner_exteriors15"
"$work/steiner_exteriors15" "$work/sixcycle15.txt"
"$work/steiner_distance15" steiner15-systems.txt --stability
c++ -O3 -std=c++17 sixcycle16.cpp -o "$work/sixcycle16"
"$work/sixcycle16" "$work/labeled16.txt"
python3 check_steiner_sixteen15.py --six-cycles "$work/labeled16.txt" "$work/residual16.txt"
"$work/steiner_exteriors15" "$work/residual16.txt"
"$work/sixcycle16" "$work/labeled17.txt" 17
python3 check_steiner_sixteen15.py --singles 17 --six-cycles "$work/labeled17.txt" "$work/residual17.txt"
"$work/steiner_exteriors15" "$work/residual17.txt" --isolate-symmetry
"$work/sixcycle16" "$work/sixcycle18.txt" 18
python3 check_steiner_sixteen15.py --singles 18 --six-cycles "$work/sixcycle18.txt" "$work/residual18.txt"
"$work/steiner_exteriors15" "$work/residual18.txt" --isolate-symmetry
python3 check_steiner_sixteen15.py --nineteen-large-leaves "$work/large19.txt"
"$work/steiner_exteriors15" "$work/large19.txt" --isolate-symmetry
python3 check_steiner_sixteen15.py --export-nine-edge-seeds 19 "$work/seeds19.txt"
"$work/sixcycle16" "$work/nine19.txt" 19 "$work/seeds19.txt"
"$work/steiner_exteriors15" "$work/nine19.txt" --isolate-symmetry
python3 check_steiner_hexagon19.py "$work/sixcycle16" "$work/hexagon19.txt"
"$work/steiner_exteriors15" "$work/hexagon19.txt" --proper-symmetry
python3 check_steiner_twodoubles15.py "$work/twodoubles20.txt"
"$work/steiner_exteriors15" "$work/twodoubles20.txt" --proper-symmetry
python3 check_steiner_sixteen15.py --twenty-large-leaves "$work/large20.txt"
"$work/steiner_exteriors15" "$work/large20.txt" --proper-symmetry
python3 check_steiner_sixteen15.py --export-nine-edge-seeds 20 "$work/seeds20.txt"
"$work/sixcycle16" "$work/nine20.txt" 20 "$work/seeds20.txt"
"$work/steiner_exteriors15" "$work/nine20.txt" --proper-symmetry
"$work/sixcycle16" "$work/empty-mask20.txt" 20 --wedges 0
test ! -s "$work/empty-mask20.txt"
"$work/sixcycle16" "$work/one-center20.txt" 20 --wedges 1
test "$(wc -l < "$work/one-center20.txt" | tr -d ' ')" = 85711
"$work/steiner_exteriors15" "$work/one-center20.txt" --proper-symmetry
for mask in 3 5 9; do
    "$work/sixcycle16" "$work/pair20-$mask.txt" 20 --wedges "$mask"
done
LC_ALL=C sort -u "$work/pair20-3.txt" "$work/pair20-5.txt" "$work/pair20-9.txt" > "$work/pairs20.txt"
test "$(wc -l < "$work/pairs20.txt" | tr -d ' ')" = 2063782
"$work/steiner_exteriors15" "$work/pairs20.txt" --proper-symmetry
for mask in 7 11 21; do
    "$work/sixcycle16" "$work/three20-$mask.txt" 20 --wedges "$mask"
done
LC_ALL=C sort -u "$work/three20-7.txt" "$work/three20-11.txt" "$work/three20-21.txt" > "$work/three20.txt"
test "$(wc -l < "$work/three20.txt" | tr -d ' ')" = 12187283
"$work/steiner_exteriors15" "$work/three20.txt" --proper-symmetry
python3 check_steiner_three_isolates20.py "$work/three-isolates20.txt"
"$work/steiner_exteriors15" "$work/three-isolates20.txt" --proper-symmetry
python3 check_steiner_thirteen_active20.py "$work/thirteen-active20.txt"
test "$(wc -l < "$work/thirteen-active20.txt" | tr -d ' ')" = 134767
"$work/steiner_exteriors15" "$work/thirteen-active20.txt" --proper-symmetry
python3 check_steiner_thirteen_active20.py --nine-supports "$work/nine-supports.txt"
test "$(wc -l < "$work/nine-supports.txt" | tr -d ' ')" = 105
c++ -O3 -std=c++17 steiner_nine_support20.cpp -o "$work/steiner_nine_support20"
"$work/steiner_nine_support20" "$work/nine-supports.txt" "$work/nine-graphs.txt"
test "$(wc -l < "$work/nine-graphs.txt" | tr -d ' ')" = 1292698
"$work/steiner_exteriors15" "$work/nine-graphs.txt" --proper-symmetry
python3 check_steiner_thirteen_active20.py --ten-supports "$work/ten-supports.txt"
test "$(wc -l < "$work/ten-supports.txt" | tr -d ' ')" = 54
"$work/steiner_nine_support20" "$work/ten-supports.txt" "$work/ten-graphs.txt" --ten
test "$(wc -l < "$work/ten-graphs.txt" | tr -d ' ')" = 11012357
"$work/steiner_exteriors15" "$work/ten-graphs.txt" --proper-symmetry
for n in 11 12 13; do
    case "$n" in
        11) seeds=25; classes=7812373 ;;
        12) seeds=9; classes=5783693 ;;
        13) seeds=4; classes=1319279 ;;
    esac
    python3 check_steiner_thirteen_active20.py --support-size "$n" "$work/supports-$n.txt"
    test "$(wc -l < "$work/supports-$n.txt" | tr -d ' ')" = "$seeds"
    "$work/steiner_nine_support20" "$work/supports-$n.txt" "$work/graphs-$n.txt" --support-size "$n"
    test "$(wc -l < "$work/graphs-$n.txt" | tr -d ' ')" = "$classes"
    "$work/steiner_exteriors15" "$work/graphs-$n.txt" --proper-symmetry
done
c++ -O3 -std=c++17 steiner_fourteen_support11.cpp -o "$work/steiner_fourteen_support11"
for cut in 30 32; do
    "$work/steiner_fourteen_support11" "$cut" "$work/fourteen-cut-$cut.txt"
done
LC_ALL=C sort -u "$work/fourteen-cut-30.txt" "$work/fourteen-cut-32.txt" > "$work/fourteen-support11.txt"
test "$(wc -l < "$work/fourteen-support11.txt" | tr -d ' ')" = 32006
"$work/steiner_exteriors15" "$work/fourteen-support11.txt" --proper-symmetry
for cut in 22 24; do
    "$work/steiner_fourteen_support11" "$cut" "$work/fourteen-cut-$cut.txt"
done
LC_ALL=C sort -u "$work/fourteen-cut-22.txt" "$work/fourteen-cut-24.txt" > "$work/fourteen-support12.txt"
test "$(wc -l < "$work/fourteen-support12.txt" | tr -d ' ')" = 8712100
"$work/steiner_exteriors15" "$work/fourteen-support12.txt" --proper-symmetry
c++ -O3 -std=c++17 steiner_high_support13.cpp -o "$work/high-support13"
for core in four three-01 three-12 three; do
    python3 check_steiner_high_support13.py "$work/incidence-$core.txt" --core "$core"
    "$work/high-support13" "$core" "$work/incidence-$core.txt" "$work/high-graphs-$core.txt"
done
LC_ALL=C sort -u "$work"/high-graphs-*.txt > "$work/high-support13.txt"
test "$(wc -l < "$work/high-support13.txt" | tr -d ' ')" = 4478555
"$work/steiner_exteriors15" "$work/high-support13.txt" --proper-symmetry
for t in 0 1 2 3 4 5; do
    case "$t" in
        0) classes=537622 ;;
        1) classes=7466977 ;;
        2) classes=20182101 ;;
        3) classes=14626297 ;;
        4) classes=2669890 ;;
        5) classes=59446 ;;
    esac
    "$work/steiner_fourteen_support11" --two-ten "$t" "$work/two-ten-$t.txt"
    test "$(wc -l < "$work/two-ten-$t.txt" | tr -d ' ')" = "$classes"
    "$work/steiner_exteriors15" "$work/two-ten-$t.txt" --proper-symmetry
done
python3 verify.py
