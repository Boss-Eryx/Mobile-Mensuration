# full.sh EP DUR -> $O/ep.mp4 (silent)
node render.js ep$(printf %02d $1).html $O/v$1.mp4 $2 2 > $O/v$1.log 2>&1
