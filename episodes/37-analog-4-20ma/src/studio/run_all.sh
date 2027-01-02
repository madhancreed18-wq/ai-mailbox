cd /tmp/b37; mkdir -p ch
seq 0 300 8998 | xargs -P2 -I{} sh -c 'a={}; b=$((a+300)); [ $b -gt 8999 ] && b=8999; f=$(printf "ch/%05d.mp4" $a); [ -s $f ] || { python3 comp.py r $a $b ch/tmp_$a.mp4 && mv ch/tmp_$a.mp4 $f; }; echo C $a $(date +%T)'
echo CHDONE
