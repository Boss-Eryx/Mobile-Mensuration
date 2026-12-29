# every Blender picture of the hollow blocks Reel. bash render_p03.sh OUTDIR   (PY = a python that has bpy)
set -e; O=$1; PY=${PY:-python3}; cd "$(dirname "$0")"; mkdir -p $O/real $O/keys; export EXT='#e0b47c,#d6a970,#c89a62'; VB=.5,.92,42,-.1,.1,.5
for s in slab block:4 block:8 block:11 block:24 plaster h:0 h:1 h:2 h:3 h:4; do $PY house.py $O/real/${s/:/}.png $s 1080 48 $VB; done
ZOOM=.82 $PY house.py $O/real/h5.png h:5 1080 48 $VB
python3 house_xray.py plan > $O/plan.txt; L(){ grep "^$1 " $O/plan.txt | cut -d' ' -f2-; }
$PY house.py $O/keys/b.png bare:6 1080 48 $(L b)
$PY house.py $O/keys/h.png h:6 1080 48 $(L h)
