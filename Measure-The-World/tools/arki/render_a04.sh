# every Blender picture of the tiles Reel, version 4. bash render_a04.sh OUTDIR   (PY = a python that has bpy)
set -e; O=$1; PY=${PY:-python3}; cd "$(dirname "$0")"; mkdir -p $O/real $O/keys; export EXT='#7fa890,#76a088,#6b937c'; VB=.5,.92,42,-.1,.1,.5
python3 house_to_room.py plan > $O/plan.txt; L(){ grep "^$1 " $O/plan.txt | cut -d' ' -f2-; }
$PY room.py $O/real/floor.png floor 1440 48 .52,.62,18.6,0,.3,0
for s in slab block:4 block:8 block:11 block:24 plaster h:0 h:1 h:2 h:3 h:4; do $PY house.py $O/real/${s/:/}.png $s 1080 48 $VB; done
ZOOM=.82 $PY house.py $O/real/h5.png h:5 1080 48 $VB
$PY room.py $O/keys/r.png done:8 1080 64 $(L r)
$PY house.py $O/keys/o.png h:6 1080 48 $(L o)
$PY house.py $O/keys/p.png h:6 864 24 $(L p)
echo ALL DONE
