cd /tmp/b37
B="python3 bench.py x"
python3 plant.py x old
$B live; $B volt; $B w2; $B w2 now; $B w3; $B w3 now; $B w4; $B w4 now; $B aa; $B act; $B act now
$B res; $B meter; $B clamp; $B cab
python3 plant.py x new; python3 plant.py x cut; python3 plant.py x off
echo ALLDONE
