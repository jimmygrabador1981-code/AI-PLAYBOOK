from PIL import Image,ImageDraw,ImageFilter,ImageChops
import subprocess,math,random,os,json,sys
source=os.path.abspath(sys.argv[1])
config=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
outdir=os.path.abspath(config.get('output_dir','animated_scenes'))
os.makedirs(outdir,exist_ok=True)
os.chdir(outdir)
W,H=480,854
dur=config.get('durations',[5.7,5.9,4.4,3.4,6.4,7,7.1,2.3])
start=[sum(dur[:i]) for i in range(len(dur))]
def run(args): subprocess.run(['ffmpeg','-loglevel','error','-y']+args,check=True)
for i,(t,secs) in enumerate(zip(start,dur)):
 run(['-ss',str(t+0.6),'-i',source,'-frames:v','1',f'frame{i}.png'])
 im=Image.open(f'frame{i}.png').convert('RGB')
 w,h=im.size
 # Keep the picture above the source's burned-in caption area.
 crop=(int(w*.13),0,int(w*.87),int(h*.74))  # Adjust for each source's caption placement.
 im=im.crop(crop).resize((W,H),Image.Resampling.LANCZOS)
 im.save(f'base{i}.png')
 p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','12','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p',f'clip{i}.mp4'],stdin=subprocess.PIPE)
 random.seed(15)
 particles=[(random.random(),random.random()) for _ in range(35)]
 for k in range(round(secs*12)):
  t=k/12
  out=im.copy()
  if i==1:
   # Rotate the circular cutter face about its centre.
   box=(45,158,435,548); patch=im.crop(box)
   mask=Image.new('L',patch.size);ImageDraw.Draw(mask).ellipse((5,5,385,385),fill=255)
   mask=mask.filter(ImageFilter.GaussianBlur(3))
   rot=patch.rotate(-t*32,resample=Image.Resampling.BICUBIC)
   out.paste(rot,box[:2],mask)
  elif i in (3,4):
   d=ImageDraw.Draw(out,'RGBA')
   # Moving particles indicate the excavated slurry flow.
   for a,b in particles:
    x=int((a*W+t*(35+25*b))%W)
    y=int(H*.54+b*H*.25+8*math.sin(t*2+a*12))
    d.ellipse((x,y,x+4,y+3),fill=(218,159,80,135))
  elif i==5:
   # Rotate the visible lining arc gently about the tunnel axis.
   box=(0,115,480,595); patch=im.crop(box)
   mask=Image.new('L',patch.size);ImageDraw.Draw(mask).arc((25,20,455,450),100,265,fill=255,width=24)
   mask=mask.filter(ImageFilter.GaussianBlur(4))
   out.paste(patch.rotate(t*3,resample=Image.Resampling.BICUBIC),box[:2],mask)
  # Subtle push or pull maintains movement between mechanical actions.
  z=1.0+0.035*(t/max(secs,1)) if i!=7 else 1.035-0.035*t/secs
  nw,nh=int(W*z),int(H*z)
  out=out.resize((nw,nh),Image.Resampling.BILINEAR)
  left=(nw-W)//2;top=(nh-H)//2
  out=out.crop((left,top,left+W,top+H))
  p.stdin.write(out.tobytes())
 p.stdin.close()
 if p.wait(): raise RuntimeError('encode failed')
open('list.txt','w').writelines(f"file 'clip{i}.mp4'\n" for i in range(len(dur)))
run(['-f','concat','-safe','0','-i','list.txt','-c','copy','-movflags','+faststart','Yangtze_Animated_Scenes.mp4'])
