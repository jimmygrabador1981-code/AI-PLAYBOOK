from PIL import Image,ImageDraw,ImageFont
import subprocess as sp, json,os,math,random,textwrap,wave
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,H=540,960
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n): return ImageFont.truetype(F,n)
fonts={n:font(n) for n in [14,17,20,23,26,30,34]}
def txt(d,p,s,n,c): d.text(p,s,font=fonts[n],fill=c)
def ln(d,p,c,w=3): d.line(p,fill=c,width=w,joint='curve')
def poly(d,p,c): d.polygon(p,fill=c)
def run(a): sp.run(['ffmpeg','-loglevel','error','-y']+a,check=True)
def wheel(d,x,y,r,t):
 d.ellipse((x-r,y-r,x+r,y+r),fill='#dc9b39',outline='#f8d483',width=4)
 for j in range(10):
  a=t*2+j*math.tau/10
  ln(d,[(x+int(r*.24*math.cos(a)),y+int(r*.24*math.sin(a))),(x+int(r*.84*math.cos(a)),y+int(r*.84*math.sin(a)))],'#5d482d',max(3,int(r*.1)))
 d.ellipse((x-r*.2,y-r*.2,x+r*.2,y+r*.2),fill='#485967',outline='#c0c9c9',width=3)
def train(d,x,y,s):
 poly(d,[(x,y),(x+int(86*s),y),(x+int(112*s),y+int(13*s)),(x+int(112*s),y+int(27*s)),(x,y+int(27*s))],'#dbe6e9')
 for j in range(5):
  xx=x+int((7+j*15)*s);d.rectangle((xx,y+int(5*s),xx+int(10*s),y+int(13*s)),fill='#27516a')
 ln(d,[(x,y+int(20*s)),(x+int(109*s),y+int(20*s))],'#13a89a',max(2,int(3*s)))
def scenery(d,k,j,t):
 # Graphic cutaway illustrations with moving components.
 if k==0:
  d.rectangle((0,390,540,640),fill='#735d4a')
  poly(d,[(0,405),(80,287),(135,320),(258,174),(350,274),(422,245),(540,388),(540,443),(0,443)],'#657a79')
  poly(d,[(171,285),(258,174),(321,238),(281,226),(253,244),(230,223)],'#d9e4df')
  for y in (470,530,598): ln(d,[(0,y),(125,y-12),(285,y+9),(540,y-7)],'#9d8063',3)
  d.rounded_rectangle((25,486,520,554),radius=33,fill='#b0bdbd')
  d.rounded_rectangle((32,494,513,547),radius=24,fill='#253b4b')
  ln(d,[(45,537),(501,537)],'#8e9fa4',3)
  if j in (1,2,3):
   x=125+int(t*13)%120
   d.rectangle((x,505,x+85,532),fill='#d99b3d');wheel(d,x+84,518,24,t)
   for z in range(7):
    xx=x+65-int((t*35+z*17)%75);d.ellipse((xx,523,xx+5,528),fill='#b2a18d')
  else: train(d,50+int(t*36)%310,506,.9)
  if j==3: txt(d,(35,566),'PERMANENT LINING',17,'#f3deba')
 elif k==1:
  d.rectangle((0,600,540,641),fill='#9b8060')
  for x in range(0,540,50):
   h=25+(x*7%74);d.rectangle((x,600-h,x+34,600),fill='#425a63')
  # three tapered wings, stepped floor plates
  cx=270;top=170
  poly(d,[(cx-93,600),(cx-40,320),(cx-11,top),(cx+9,top),(cx+44,320),(cx+93,600)],'#b6c8ce')
  poly(d,[(cx,top),(cx+9,top),(cx+44,320),(cx+93,600),(cx+20,600)],'#648694')
  for y in range(245,593,13):
   wid=11+(y-top)*.19;ln(d,[(cx-wid,y),(cx+wid*.7,y)],'#547481',2)
  if j in (1,2):
   for z in range(4):
    y=300+z*51; x=int((t*42+z*67)%620)-60
    ln(d,[(x,y),(x+27,y-4),(x+51,y)],'#70dcd3',3)
  if j==3:
   y=560-int(t*40)%300;d.rounded_rectangle((258,y,271,y+18),radius=3,fill='#f4b64e')
  if j==4:
   d.rectangle((151,600,390,622),fill='#777f80')
 elif k==2:
  poly(d,[(0,540),(100,505),(205,571),(342,510),(540,528),(540,641),(0,641)],'#456e63')
  for x in (95,290,455):
   poly(d,[(x,391),(x+18,391),(x+26,585),(x-8,585)],'#9aadb1')
  d.rectangle((12,357,527,387),fill='#718f9b')
  d.rectangle((12,348,527,359),fill='#c6d2d2')
  ln(d,[(15,348),(526,348)],'#f2d69b',3)
  for x in range(20,500,45): ln(d,[(x,343),(x+20,343)],'#f8e5ae',3)
  if j in (2,3):
   x=40+int(t*33)%390
   ln(d,[(x,382),(x,420),(x+80,420),(x+80,382)],'#eab34f',6)
   d.rectangle((x+5,407,x+75,416),fill='#d4a44d')
   for z in range(4):d.ellipse((x+z*18+5,393,x+z*18+10,398),fill='#d4a44d')
  else:
   x=15+int(t*60)%420
   d.rounded_rectangle((x,331,x+37,345),radius=5,fill='#d99645')
   d.rectangle((x+8,334,x+20,339),fill='#527485')
 elif k==3:
  d.rectangle((0,229,540,369),fill='#17647e')
  for y in range(242,365,20):
   ln(d,[(x,y+3*math.sin(x*.05+t*2)) for x in range(0,541,8)],'#4b9eaa',2)
  poly(d,[(0,365),(145,392),(254,420),(540,410),(540,641),(0,641)],'#806a55')
  for y in (450,510,575):ln(d,[(0,y-20),(200,y),(540,y-8)],'#a48968',3)
  for y in (480,563):
   d.rounded_rectangle((25,y,520,y+52),radius=25,fill='#b6c4c6')
   d.rounded_rectangle((31,y+6,514,y+46),radius=19,fill='#263e50')
  if j in (1,2):
   x=155+int(t*15)%180;d.rectangle((x,489,x+62,520),fill='#d99a39');wheel(d,x+61,504,19,t)
  else:train(d,45+int(t*45)%330,490,.8)
  for x in (110,270,430):d.rectangle((x,526,x+9,562),fill='#9aaeb4')
 elif k==4:
  d.rectangle((0,252,540,420),fill='#16607a')
  for y in range(260,420,23):ln(d,[(x,y+3*math.sin(x*.04+t*2)) for x in range(0,541,8)],'#4a9eab',2)
  poly(d,[(0,420),(85,445),(150,555),(400,555),(480,446),(540,420),(540,641),(0,641)],'#79654f')
  d.rectangle((70,552,465,602),fill='#aebdc0')
  d.rectangle((78,563,460,590),fill='#334c5b')
  if j in (0,1):
   y=380+int(25*math.sin(t*1.2));x=95+int(t*12)%80
  elif j==2:
   y=400+min(145,int(t*15));x=180
  else:y=535;x=180
  d.rectangle((x,y,x+170,y+38),fill='#b9c8cb',outline='#e0e7df',width=3)
  for z in range(4):d.rectangle((x+9+z*39,y+9,x+35+z*39,y+29),fill='#344e60')
  if j==2:
   for xx in (x+20,x+145):ln(d,[(xx,260),(xx,y)],'#f1cc77',3)
  if j==1:
   poly(d,[(28,399),(85,399),(103,413),(20,413)],'#e2a446')
   ln(d,[(100,406),(x,399)],'#d1d8cc',2)
def frame(k,j,t,caption,progress):
 im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
 for y in range(H):
  u=y/H;d.line((0,y,W,y),fill=(int(12+14*u),int(29+20*u),int(46+24*u)))
 txt(d,(28,27),'BUILT TO RUN',20,'#69ded0')
 txt(d,(28,59),'ENGINEERING SHORTS',14,'#a2b7c6')
 labels=[['ALPINE RAIL LINK','TUNNEL BORING','CUTTING ROCK','TUNNEL LINING','NEXT PHASE'],['JEDDAH TOWER','WIND AND SHAPE','STRUCTURAL CORE','VERTICAL LOGISTICS','PROJECT STATUS'],['THULBA VIADUCT','BUILD IN STAGES','FORMWORK BELOW','CLEAR DECK','BRIDGE REPLACEMENT'],['HUDSON TUNNEL','PALISADES ROCK','MIXED GROUND','TWIN TUBES','RAIL CONNECTION'],['IMMERSED TUNNEL','FLOAT AND TOW','CONTROLLED SINK','CONNECT ELEMENTS','ROAD AND RAIL']]
 txt(d,(28,92),labels[k][j],26,'#f5d18b')
 d.rounded_rectangle((18,132,522,650),radius=16,fill='#18374c',outline='#527186',width=2)
 # Clip the illustration to its panel.
 panel=Image.new('RGB',(504,500),'#18374c');pd=ImageDraw.Draw(panel)
 # scenery uses coordinates relative to the full frame
 temp=Image.new('RGB',(540,660),'#18374c');scenery(ImageDraw.Draw(temp),k,j,t)
 im.paste(temp.crop((18,142,522,642)),(18,142))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((18,671,522,875),radius=16,fill='#1c364b')
 # Wrap at actual pixel width.
 words=caption.split();lines=[];line=''
 for word in words:
  candidate=(line+' '+word).strip()
  if d.textlength(candidate,font=fonts[23])>466 and line:lines.append(line);line=word
  else:line=candidate
 if line:lines.append(line)
 size=23 if len(lines)<=5 else 20
 for q,s in enumerate(lines[:6]):txt(d,(36,683+q*(size+5)),s,size,'#f0f4f4')
 d.rectangle((25,907,515,912),fill='#38566a')
 d.rectangle((25,907,25+490*progress,912),fill='#69ded0')
 txt(d,(27,925),'ILLUSTRATED EXPLAINER',14,'#9db3c2')
 return im
episodes=json.load(open('episodes.json'))
for k,ep in enumerate(episodes):
 folder=ep['slug'];os.makedirs(folder,exist_ok=True)
 durations=[]
 for j,script in enumerate(ep['lines']):
  path=f'{folder}/line{j}.txt';open(path,'w').write(script)
  run(['-f','lavfi','-i',f'flite=textfile={path}:v=awb','-ar','24000','-ac','1',f'{folder}/raw{j}.wav'])
  with wave.open(f'{folder}/raw{j}.wav') as a: dur=a.getnframes()/a.getframerate()
  frames=math.ceil((dur+.48)*12);dur=frames/12;durations.append(dur)
  run(['-i',f'{folder}/raw{j}.wav','-af',f'adelay=180,apad,atrim=duration={dur}','-ar','24000','-ac','1',f'{folder}/pad{j}.wav'])
 total=sum(durations)
 if total>90:raise RuntimeError('Duration over limit')
 p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','12','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p',f'{folder}/visual.mp4'],stdin=sp.PIPE)
 elapsed=0
 for j,dur in enumerate(durations):
  for z in range(round(dur*12)):
   t=z/12; p.stdin.write(frame(k,j,t,ep['lines'][j],(elapsed+t)/total).tobytes())
  elapsed+=dur
 p.stdin.close()
 if p.wait():raise RuntimeError('Video encode failed')
 open(f'{folder}/audio-list.txt','w').writelines(f"file 'pad{j}.wav'\n" for j in range(len(durations)))
 run(['-f','concat','-safe','0','-i',f'{folder}/audio-list.txt','-c:a','pcm_s16le',f'{folder}/narration.wav'])
 run(['-i',f'{folder}/visual.mp4','-i',f'{folder}/narration.wav','-vf','fps=24','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',f'Built_to_Run_{folder}.mp4'])
 print(folder,round(total,2),flush=True)
