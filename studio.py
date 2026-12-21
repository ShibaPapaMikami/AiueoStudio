import tkinter as tk
from tkinter import ttk,filedialog,messagebox
import sys,os,threading,queue,webbrowser
from pipeline import process,ROOT
from PIL import Image,ImageTk
r=tk.Tk();r.title('あいうえお工房    0.3.0 β');r.configure(bg='#201e29');r.geometry('980x765');r.minsize(915,740)
bg='#201e29';fg='#fff6ef';accent='#ffc29f'
def label(parent,t,size=11,c=fg):
 l=tk.Label(parent,text=t,font=('Yu Gothic UI',size,'bold'),bg=bg,fg=c,anchor='w');l.pack(fill='x',pady=4);return l
left=tk.Frame(r,bg=bg);left.pack(side='left',anchor='n',padx=26,pady=18)
right=tk.Frame(r,bg=bg);right.pack(expand=True,fill='both',padx=14,pady=20)
label(left,'あいうえお工房   /   Aiueo Studio',18,accent)
label(left,'Tripo Smart Mesh    •    表情セット作成',12)
src=tk.StringVar(value=sys.argv[1] if len(sys.argv)>1 else str(ROOT/'samples/1A.fbx'))
def choose():
 f=filedialog.askopenfilename(filetypes=[('頭部 FBX','*.fbx')])
 if f:src.set(f)
label(left,'01    髪なし・少し口を開いた頭部',11,accent)
ttk.Entry(left,textvariable=src,width=53).pack(fill='x',pady=6)
row=tk.Frame(left,bg=bg);row.pack(fill='x')
ttk.Button(row,text='FBXを選ぶ',command=choose).pack(side='left')
for a in ('1A','1B','3A'):
 ttk.Button(row,text=a,width=7,command=lambda t=a:src.set(str(ROOT/'samples'/f'{t}.fbx'))).pack(side='left',padx=4)
label(left,'02    口の位置と幅   /   自動推定からの補正',11,accent)
sl=[]
for title,limit in [('高さ   + 上',20),('奥行   + 奥',20),('幅  %',15)]:
 row=tk.Frame(left,bg=bg);row.pack(fill='x')
 tk.Label(row,text=title,bg=bg,fg=fg,width=11,anchor='w').pack(side='left')
 v=tk.IntVar();sl.append(v)
 tk.Scale(row,from_=-limit,to=limit,orient='horizontal',variable=v,length=273,bg=bg,fg=fg,highlightthickness=0,troughcolor='#474054',activebackground=accent).pack(side='left')
ttk.Button(left,text='補正をゼロに戻す',command=lambda:[v.set(0) for v in sl]).pack(anchor='w',pady=4)
import json,copy
from tkinter.colorchooser import askcolor
default=json.loads((ROOT/'engine/palette.json').read_text(encoding='utf-8-sig'))
palette=copy.deepcopy(default)
label(left,'03    パーツの色   /   眼球と上の歯は自動交換',11,accent)
colors=tk.Frame(left,bg=bg);colors.pack(fill='x')
buttons={}
def update_colors():
 for name,w in buttons.items():
  rgb=palette[name][1]
  w.configure(bg='#'+''.join('%02x'%round(255*min(1,c)**(1/2.2)) for c in rgb),fg='white' if sum(rgb)<.9 else bg)
def recolor(name):
 _,code=askcolor(color=buttons[name]['bg'],parent=r)
 if not code:return
 rgb=[(int(code[i:i+2],16)/255)**2.2 for i in [1,3,5]]
 palette[name][1]=rgb;palette[name][0]=[v*(.42 if name.startswith('Sclera') else 1) for v in rgb]
 update_colors()
for name,title in zip(default,['歯','舌','まつ毛','白目']):
 w=tk.Button(colors,text=title,width=7,command=lambda n=name:recolor(n));w.pack(side='left',padx=2);buttons[name]=w
ttk.Button(colors,text='初期色',width=7,command=lambda:(palette.update(copy.deepcopy(default)),update_colors())).pack(side='left',padx=5)
update_colors()
label(left,'04    出力内容',11,accent)
mode=ttk.Combobox(left,state='readonly',values=['Blender 再生版 ＋ 手動版','Blender ＋ 4方向の比較表','Blender ＋ 比較表 ＋ 8秒の動画'])
mode.current(1);mode.pack(fill='x',pady=5)
q=queue.Queue();job=None
def worker(args):
 try:q.put(('done',process(*args,notify=lambda m:q.put(('msg',m)))))
 except Exception as err:q.put(('error',str(err)))
def start():
 h,d,w=[v.get() for v in sl]
 args=(src.get(),['blend','check','video'][mode.current()],h,d,1+w/100,copy.deepcopy(palette))
 btn.config(state='disabled');op.config(state='disabled');bar.start()
 threading.Thread(target=worker,args=(args,),daemon=True).start()
btn=tk.Button(left,text='表情を作成',bg=accent,fg=bg,font=('Yu Gothic UI',13,'bold'),command=start);btn.pack(fill='x',pady=8)
bar=ttk.Progressbar(left,mode='indeterminate');bar.pack(fill='x')
status=label(left,'準備完了   /   ローカル処理',10)
op=ttk.Button(left,text='結果フォルダを開く',command=lambda:os.startfile(job),state='disabled');op.pack(fill='x')
head=label(right,'見本  1A    /    正面・45°・75°・90°',12,accent)
pic=tk.Label(right,bg=bg);pic.pack(expand=True)
def preview(path):
 im=Image.open(path);im.thumbnail((510,555),Image.Resampling.LANCZOS)
 pic.image=ImageTk.PhotoImage(im);pic.configure(image=pic.image)
preview(ROOT/'sample.jpg')
ttk.Button(right,text='Tripoで頭部を作る ↗（PR・紹介リンク）',command=lambda:webbrowser.open_new_tab('https://tripo.pxf.io/yZXrkV?p.invite_code=HQ2VPA')).pack(pady=3)
label(right,'比較表は結果フォルダの Check.jpg で拡大できます',10)
def tick():
 global job
 while not q.empty():
  kind,value=q.get()
  if kind=='msg':status.config(text=str(value)[0:44]);continue
  btn.config(state='normal');bar.stop()
  if kind=='error':
   status.config(text='停止   /   入力または接合条件を確認');messagebox.showerror('作成を停止しました',value);continue
  job=value;op.config(state='normal');status.config(text='完了   /   新しいフォルダに保存しました')
  if (job/'Check.jpg').exists():preview(job/'Check.jpg');head.config(text=job.name)
  else:pic.configure(image='');head.config(text='Blenderファイルを作成しました')
 r.after(120,tick)
r.protocol('WM_DELETE_WINDOW',lambda:r.destroy() if btn['state']!='disabled' else messagebox.showinfo('作成中','完了までお待ちください。'))
tick()
if '--smoke' in sys.argv:r.withdraw();r.after(400,r.destroy)
r.mainloop()

