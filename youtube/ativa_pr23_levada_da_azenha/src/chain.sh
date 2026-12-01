cd "$(dirname "$0")"
while pgrep -f "seg.py|clips.py" >/dev/null; do sleep 15; done
echo "== shorts"; python3 az_short.py story studio quiz_trail quiz_stone || echo SHORT_FAIL
echo "== wide"; python3 az_wide.py && cd wout && N=ativa_pr23_levada_da_azenha_slow_walk_1920x1080 && ffmpeg -loglevel error -y -i ${N}_master.mp4 -c:v libx264 -preset slow -b:v 2500k -maxrate 3300k -bufsize 6600k -pass 1 -passlogfile pz -an -f null /dev/null && ffmpeg -loglevel error -y -i ${N}_master.mp4 -c:v libx264 -preset slow -b:v 2500k -maxrate 3300k -bufsize 6600k -pass 2 -passlogfile pz -profile:v high -pix_fmt yuv420p -c:a copy -movflags +faststart $N.mp4; cd ..
echo "== tall"; python3 -I -c "import json;print('\n'.join(w['key'] for w in json.load(open('plan_tall.json'))))" | PLAN=$PWD/plan_tall.json xargs -P 3 -I{} python3 -I seg.py {} tall
for l in en ru pt de; do python3 az_tall.py build $l || echo TALL_FAIL; done
echo CHAINDONE
