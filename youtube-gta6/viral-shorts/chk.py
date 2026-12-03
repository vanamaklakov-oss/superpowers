import importlib,json,sys,os,glob
sys.path.insert(0,'/home/user/bd'); sys.path.insert(0,'/home/user/viral'); import build
BAD={'rd1.mp4':[(0,3.2),(9.5,11.8),(17.5,21),(50.5,60)],'rd2.mp4':[(0,3),(9.6,14.8),(25,30),(53,60)],'cp1.mp4':[(0,2.8),(10.5,17.5),(48.5,53.5),(114,132)],'cp2.mp4':[(0,14),(77,91),(167,192),(214.5,217.5),(243,250),(258,264),(293,310)],'clip2.mov':[(8.5,12.5),(30.2,34.2)],'trailer.mov':[(38,42.5),(91,95.5),(112.8,115.6)]}
for cf in sorted(glob.glob('/home/user/viral/cfg_*.py')):
    n=cf.split('cfg_')[1][:-3]; C=importlib.import_module('cfg_'+n); d=f'/home/user/viral/{n}'
    try: W=[build.split_words(json.load(open(f'{d}/v{i:02d}.mp3.json'))) for i in range(len(C.LINES))]
    except Exception as e: print(n,'no tts'); continue
    st,t=[],0.0
    for w in W: st.append(t); t+=0.2+w[-1]['s']+w[-1]['d']+0.35
    TOT=t+0.8; en=st[1:]+[TOT]
    for i,sh in enumerate(C.SHOTS):
        L=(en[i]-st[i])/len(sh)
        for j,s in enumerate(sh):
            f=s.split(':')
            if f[0]!='V': continue
            a=float(f[2]); b=a+L
            for x,y in BAD.get(f[1],[]):
                if a<y and b>x: print(n,i,s,f'{a:.1f}-{b:.1f}')
