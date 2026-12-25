# stills.sh EP times... -> contact sheet (6 across) in $O
set -e; e=$1; shift; t=$(echo $*|tr ' ' ,); node render.js ep$(printf %02d $e).html $O/s$e 0 1 $t
i=(); for x in $*; do i+=(-i $O/s$e-$x.png); done; n=$#
ffmpeg -y -loglevel error "${i[@]}" -filter_complex "$(for((j=0;j<n;j++));do echo -n "[$j]scale=360:-1[a$j];";done)$(for((j=0;j<n;j++));do echo -n "[a$j]";done)concat=n=$n:v=1,tile=6x$(((n+5)/6))" -frames:v 1 $O/sheet$e.png
