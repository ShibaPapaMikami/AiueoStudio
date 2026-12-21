from pathlib import Path
import os,sys,json,hashlib,subprocess,shutil,tempfile,datetime,argparse
ROOT=Path(__file__).resolve().parent
ENGINE=ROOT/'engine'
def process(source,mode='check',height=0,depth=0,width=1.,palette=None,notify=print):
 import scipy,networkx,numpy,PIL
 src=Path(source).resolve()
 if not src.is_file() or src.suffix.lower()!='.fbx':raise ValueError('頭部FBXを選択してください')
 if not (-20<=height<=20 and -20<=depth<=20 and .85<=width<=1.15):raise ValueError('高さ・奥行は±20、幅は0.85〜1.15')
 blender=os.getenv('KNIGHT_BLENDER') or 'C:/Program Files/Blender Foundation/Blender 4.4/blender.exe'
 if not Path(blender).exists():raise FileNotFoundError(blender)
 if mode=='video' and not all(shutil.which(x) for x in ('ffmpeg','ffprobe')):raise ValueError('ffmpeg / ffprobe が必要です')
 parent=ROOT/'runs';parent.mkdir(exist_ok=True)
 job=Path(tempfile.mkdtemp(prefix=datetime.datetime.now().strftime('%m%d_%H%M%S_')+src.stem[:20]+'_',dir=parent))
 notify(str(job))
 for f in ENGINE.iterdir():
  if f.suffix in ('.py','.json','.npz','.png'):shutil.copy(f,job)
 if palette is not None:(job/'palette.json').write_text(json.dumps(palette,indent=2))
 (job/'config.json').write_text(json.dumps(dict(file=src.name,sha256=hashlib.sha256(src.read_bytes()).hexdigest(),height=height,depth=depth,width=width,mode=mode),indent=2))
 py=[sys.executable,'-X','utf8'];b=[blender,'-b','--factory-startup','--disable-autoexec','--python-exit-code','11']
 def run(label,args):
  notify(label)
  with open(job/'build.log','ab') as log:
   r=subprocess.run(args,cwd=job,stdout=log,stderr=subprocess.STDOUT,creationflags=0x08000000)
  if r.returncode:
   tail=(job/'build.log').read_text(encoding='utf8',errors='replace').splitlines()
   raise RuntimeError(label+' / '+next((x for x in reversed(tail) if 'Error:' in x),str(r.returncode))+'\n'+str(job/'build.log'))
 run('01  FBXを読み込み中',b+['-P','import_head.py','--',src])
 run('02  口と頬の接合を検査中',py+['rig.py'])
 run('03  まばたき・母音・口内を作成中',b+[ENGINE/'Knight_U13.blend','-P','make.py','--','A'])
 run('04  7つの表情を確認中',b+['Animation.blend','-P','manual.py','--','Head'])
 if mode!='blend':
  run('05  4方向をレンダリング中',b+['Animation.blend','-P','render.py','--']+(['test'] if mode=='check' else [])+['final'])
  run('06  比較表を作成中',py+['sheet.py'])
 if mode=='video':
  run('07  動画を作成中',py+['movie.py'])
  n=subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0','Preview.mp4'],cwd=job,creationflags=0x08000000)
  if int(n.strip())!=192:raise ValueError('動画フレーム数に問題があります')
 notify('完了  '+str(job))
 return job
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('source');a.add_argument('--mode',choices=['blend','check','video'],default='check')
 for k,v in [('height',0),('depth',0),('width',1.)]:a.add_argument('--'+k,type=type(v),default=v)
 process(**vars(a.parse_args()))

