python3 data.py >/dev/null && python3 - <<'P'
s=open('src.html').read();d=open('data.json').read().replace('<','\\u003c')
open('index.html','w').write(s.replace('/*DATA*/',d))
P
