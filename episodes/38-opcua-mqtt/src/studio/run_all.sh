# 6237 frames in 300-frame chunks, 2 workers, resumable
cd /tmp/bl; mkdir -p ch
seq 0 300 6236 | xargs -P2 -I{} sh -c 'a={}; b=$((a+300)); [ $b -gt 6237 ] && b=6237; f=$(printf "ch/%05d.mp4" $a); [ -s $f ] || { python3 comp.py r $a $b ch/tmp_$a.mp4 && mv ch/tmp_$a.mp4 $f; }; echo C $a $(date +%T)'
echo CHDONE
