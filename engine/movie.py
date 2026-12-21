import sys
tag='TEST'
import json,subprocess
from PIL import Image,ImageDraw,ImageFont
frames=json.load(open("frames.json"))
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/meiryob.ttc',n)
large=font(37);small=font(28)
dark='#1b1924';white='#fff6ed';peach='#ffc4a4'
pr=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 2560x1440 -r 24 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p -movflags +faststart Knight_Tripo_'.split()[:-1]+['Preview.mp4'],stdin=subprocess.PIPE)
last=None
for t,f in enumerate(frames):
 key=min(6,(t+6)//28)
 if last!=(key,f):
  im=Image.new('RGB',(2560,1440),dark);d=ImageDraw.Draw(im)
  for i,a in enumerate([0,45,75,90]):
   d.text((320+i*640,35),['正面  0°','斜め  45°','斜め  75°','真横  90°'][i],font=small,anchor='mm',fill=white)
   pic=Image.open(f'final/{a}_{f:03}.png').convert('RGB')
   cx=[480,444,425,415][i];mx=[480,358,311,301][i]
   im.paste(pic.crop((cx-333,0,cx+333,876)).resize((636,836),Image.Resampling.LANCZOS),(i*640+2,70))
   im.paste(pic.crop((mx-126,500,mx+126,672)).resize((636,434),Image.Resampling.LANCZOS),(i*640+2,911))
  d.text((90,1393),tag,font=large,anchor='mm',fill=peach)
  for j,n in enumerate(['閉じ口','あ','い','う','え','お','閉じ口']):
   x=320+j*320
   if j==key:d.rounded_rectangle((x-104,1362,x+104,1428),33,fill=peach)
   d.text((x,1393),n,font=large,anchor='mm',fill=dark if j==key else white)
  if f in [1,13,29,57,85,113,141]:im.resize((1280,720),Image.Resampling.LANCZOS).save(tag+'pose%d.jpg'%f,quality=95)
  last=(key,f);data=im.tobytes()
 pr.stdin.write(data)
pr.stdin.close();assert pr.wait()==0
