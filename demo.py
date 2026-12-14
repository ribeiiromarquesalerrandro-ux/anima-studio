import math as m,subprocess as s
from PIL import Image,ImageDraw
import random
random.seed(7)
p=s.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','24','-i','-','-f','lavfi','-i','aevalsrc=0.11*sin(2*PI*(220+110*mod(floor(t*2)\\,3))*t)*exp(-5*mod(t\\,0.5)):d=6','-c:v','libvpx-vp9','-threads','4','-speed','5','-crf','31','-b:v','0','-pix_fmt','yuv420p','-c:a','libopus','-b:a','36k','demo.webm'],stdin=s.PIPE)
bg=Image.new('RGB',(540,960)); d=ImageDraw.Draw(bg)
for i in range(640,0,-1):
 k=1-i/640;d.ellipse((270-i,420-i,270+i,420+i),(int(10+67*k*k),int(13+42*k*k),int(32+155*k*k)))
for j in range(165):
 x,y=random.randrange(540),random.randrange(960);d.ellipse((x,y,x+2,y+2),'#8a95cd')
for f in range(144):
 a=m.tau*f/144;im=bg.copy();d=ImageDraw.Draw(im)
 def point(x,y,z):
  u,w=x*m.cos(a)-z*m.sin(a),x*m.sin(a)+z*m.cos(a)
  v,z=y*.94-w*.342,w*.94+y*.342
  return (270+u*760/(760-z),447+20*m.sin(a)+v*760/(760-z),z)
 ring=[point(170*m.cos(j*m.pi/3),0,170*m.sin(j*m.pi/3)) for j in range(6)]
 faces=[]
 for j in range(6):
  for sign in [-1,1]:
   tri=[ring[j-1],ring[j],point(0,sign*237,0)]
   faces.append((sum(t[2] for t in tri),tri,(['#a4fced','#50cdeb','#60a1ff','#87f8dd','#91a6ff','#e3fcfc'] if sign<0 else ['#4955ba','#7246c9','#4474c9','#35699f','#6e49da','#4349b0'])[j]))
 for _,tri,col in sorted(faces,key=lambda t:t[0]):d.polygon([t[:2] for t in tri],fill=col,outline='#caf9ff')
 for j in range(4):
  b=a*2+j*m.pi/2;x=270+225*m.cos(b);y=447+86*m.sin(b)-.34*(x-270)
  if m.sin(b)>0 or abs(x-270)>168:d.ellipse((x-8,y-8,x+8,y+8),'#ecff86')
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0
