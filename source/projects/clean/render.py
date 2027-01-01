from board import *
w=int(os.environ.get('WIDTH',896));p=Film(w,scene);scr=st.Screen('rock',w,1,p)
def frame(t):return bytes(scr.render(t))
for key in sys.argv[1:]:
 if len(key)>1:
  ks=key.split(',');sheet=Image.new('RGB',(4*352,198*((len(ks)+3)//4)))
  for i,q in enumerate(ks):
   a,*b=q.split(':');tt=mix(A(a),Q[a]['next'],float(b[0]) if b else .5)
   im=Image.frombytes('RGBA',(w,p.height),frame(tt));sheet.paste(im.resize((352,198)),(352*(i%4),198*(i//4)))
  sheet.save(HERE/('check'+key[0]+'.jpg'),quality=94)
  continue
 rows=[i for i in C if i['id'][0]==key]
 j=round(rows[0]['start']*30) if key!='a' else 0; end=round(rows[-1]['next']*30)
 out=HERE/(os.environ.get('PREFIX','')+key+'.mp4')
 proc=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{p.height}','-r','30','-i','-','-an','-pix_fmt','yuv420p','-c:v','libx264','-crf','15','-preset','veryfast','-threads','2',str(out)],stdin=sp.PIPE)
 now=time.time();i=0
 while j<end:
  t=max(j/30,rows[0]['start']);rgb=frame(t);r=min(end-j,2 if key in 'cd' or kfast(t) else 3)
  for _ in range(r):proc.stdin.write(rgb)
  j+=r;i+=1
  if i%60==0:print(key,j,end,time.time()-now,flush=True)
 proc.stdin.close();assert proc.wait()==0
