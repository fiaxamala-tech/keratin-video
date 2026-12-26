import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
n=sys.argv[1]; step=float(sys.argv[2]) if len(sys.argv)>2 else 3; a0=float(sys.argv[3]) if len(sys.argv)>3 else 0; a1=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
src=f'/home/claude/g1/src_{n}.MOV'
if not os.path.exists(src):
    import glob; src=[p for p in glob.glob(f'/mnt/user-data/uploads/*IMG_{n}.MOV')][0]
dur=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',src]))
ts=[]; t=a0
while t<min(dur,a1): ts.append(t); t+=step
W=180; ims=[]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else None
for t in ts:
    o=f'/tmp/cs_{n}_{t:.1f}.jpg'
    subprocess.run(['ffmpeg','-v','0','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'scale={W}:-2',o])
    im=Image.open(o).convert('RGB'); d=ImageDraw.Draw(im); d.rectangle([0,0,70,26],fill=(0,0,0)); d.text((3,2),f'{t:.0f}',fill=(255,255,0),font=f); ims.append(im)
cols=10; h=ims[0].size[1]; rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(W*cols,h*rows))
for i,im in enumerate(ims): sheet.paste(im,((i%cols)*W,(i//cols)*h))
sheet.save(f'/home/claude/g2/sh29/{n}.jpg',quality=80); print(n,dur,len(ims),sheet.size)
