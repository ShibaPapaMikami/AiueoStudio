from PIL import Image,ImageFont,ImageDraw
fs=[1,13,29,57,79,85,106,113,141,160]
im=Image.new('RGB',(1740,3560),'#1b1924')
d=ImageDraw.Draw(im)
def txt(x,y,t):
 d.text((x,y),t,fill='#ffceac',font=ImageFont.truetype('C:/Windows/Fonts/meiryob.ttc',31),anchor='mm')
for i,a in enumerate([0,45,75,90]):
 txt(338+400*i,30,str(a)+'°')
 for j,f in enumerate(fs):
  if i==0:txt(68,235+350*j,['閉','瞬き','あ','い','い→う','う','う→え','え','お','お→閉'][j])
  p=Image.open(f'final/{a}_{f:03}.png')
  x=[480,410,365,348][i]
  im.paste(p.crop((x-300,219,x+300,744)).resize((398,348),Image.Resampling.LANCZOS),(138+400*i,60+350*j))
im.save('Check.jpg',quality=96)
im.resize((696,1424)).save('Small.jpg',quality=93)
