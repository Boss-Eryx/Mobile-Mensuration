# every Blender picture of the cool roof Reel. bash render_p04.sh OUTDIR   (PY = a python that has bpy)
set -eo pipefail; O=$1; PY=${PY:-python3}; cd "$(dirname "$0")"; mkdir -p $O/real $O/keys; export OV=.5 EXT='#9fb4bd,#93a9b3,#869ca7'; VB=.5,.92,42,-.1,.1,.5
for s in slab block:4 block:8 block:11 block:24 plaster h:0 h:1 h:2 h:3 h:4; do [ -s $O/real/${s/:/}.png ] || $PY house.py $O/real/${s/:/}.png $s 1080 48 $VB; done
ZOOM=.82 $PY house.py $O/real/h5.png h:5 1080 48 $VB
ROOF=f6f6f2 $PY house.py $O/keys/h.png h:6 1080 48 $(python3 house_roof.py plan)
echo PICTURES DONE
# then: for p in 0 1 2 3; do python3 house_roof.py $O/keys $O/orb $p 4 & done; wait
