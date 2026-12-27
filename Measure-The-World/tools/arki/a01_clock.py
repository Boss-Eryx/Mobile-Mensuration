"""One clock for picture and sound of the first Arki-Boy Reel. Writes ../render/a01.json.
Cuts fall on the beat; the build scene is counted in beats, and falls use real gravity (as in the skill's physics.py)."""
import json,math
BPM=84;B=60/BPM;LEN=67.84
# (start in the new recording, pause wanted after the cue)
S=[[(0,.35),(2.10,.25),(3.70,.9)],[(7.41,.3),(8.93,.35),(10.71,.4),(12.16,.7)],[(15.69,.3),(17.20,.4),(19.35,.35),(23.15,.8)],[(26.03,.3),(28.26,1.1)],[(31.93,.3),(34.55,.7),(38.23,.35),(39.34,.8)],[(40.83,.8),(45.23,1.0)],[(48.35,.4),(51.92,.35),(53.56,.6)],[(55.42,.4),(59.04,.9)],[(60.49,.4),(63.19,.25),(64.73,.25)],[(66.71,0)]]
# points inside the cues: old recording time -> new recording time, from align.py
M={2.30:2.26,3.95:3.82,4.30:4.21,5.68:5.55,9.50:9.02,9.60:9.24,10.15:9.73,11.40:10.82,11.50:10.98,12.10:11.49,12.98:12.26,13.00:12.28,13.40:12.65,14.50:13.70,18.20:17.24,18.30:17.37,20.40:19.44,20.41:19.45,21.80:20.72,24.50:23.27,27.50:26.27,29.60:28.27,32.20:30.80,32.36:30.92,34.40:33.09,35.87:34.55,36.10:34.77,36.20:34.87,36.40:35.07,37.70:36.32,38.30:36.92,38.40:37.02,39.80:38.33,39.85:38.39,40.90:39.39,40.95:39.43,41.50:39.95,43.40:41.79,45.20:43.46,45.30:43.56,47.17:45.33,47.20:45.36,48.70:46.79,51.90:49.94,52.20:50.13,54.30:52.04,55.30:53.00,56.10:53.64,56.12:53.66,57.00:54.66,59.40:56.99,60.60:58.23,61.55:59.14,61.60:59.19,62.80:60.36,65.70:63.26}
f=[c for s in S for c in s];t=.30;cues=[];sc=[];i=0;build=None
up=lambda v:math.ceil(v/B-1e-6)*B
for k,s in enumerate(S):
    if k==8:build=up(t-.1);t=build+12*B+.25;sc.append(build+12*B)
    elif k==9:pass
    elif k:c=up(t-.12);sc.append(c);t=c+.25
    else:sc.append(0.)
    for a,g in s:
        b=f[i+1][0] if i+1<len(f) else LEN+.0;cues.append([a,b,round(t,3)]);t+=b-a+g;i+=1
end=cues[-1][2]+LEN-f[-1][0];dur=round((up(end+1.5))*30)/30
hit=[round(build+x*B,4) for x in(6,6.5,7,7.5,8,8.5,9)]
J=dict(bpm=BPM,beat=B,dur=dur,scenes=[round(v,4) for v in sc],cues=cues,map=sorted(M.items()),build=round(build,4),hits=hit,reveal=round(build+10*B,4),last=cues[-1][2])
json.dump(J,open('../render/a01.json','w'));print('dur',dur,'scenes',[round(v,2) for v in sc],'build',round(build,2),'reveal',J['reveal'],'last',J['last'],'voice end',round(end,2))
