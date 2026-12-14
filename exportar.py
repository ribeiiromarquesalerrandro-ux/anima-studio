"""Offline MP4 export for Anima v1. Requires Python 3 and FFmpeg with drawtext."""
import json, subprocess, argparse, tempfile, math
from pathlib import Path

cli=argparse.ArgumentParser()
cli.add_argument('project',type=Path)
cli.add_argument('video',type=Path)
cli.add_argument('output',type=Path)
cli.add_argument('--width',type=int,default=1080,choices=[720,1080,2160])
args=cli.parse_args()
data=json.loads(args.project.read_text(encoding='utf8'))
video=args.video.resolve()
if data['format']!='anima/1' or data['file']!=video.name or (data['size']!=video.stat().st_size and not (data['size']==0 and video.name=='demo.webm')):
    cli.error('Selecione o vídeo original')
start,end,on,off,zone,gain=[float(data[k]) for k in ('start','end','onset','off','zone','gain')]
duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(video)]))
if not (0<=start<end<=duration+.01 and 0<=gain<=100 and zone in (.2,.5,.8)):
    cli.error('Ajustes inválidos')
w=args.width
h=w*16//9
filters=f'setpts=PTS-STARTPTS,fps=30,tpad=stop_mode=clone:stop_duration=0.1,scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih):color=0x101117,setsar=1'
with tempfile.TemporaryDirectory() as folder:
    line=data['line'].strip()
    if line:
        if not(0<=on<off<=duration+.01 and len(line)<=60 and line.isprintable()):
            cli.error('Legenda inválida')
        Path(folder,'text.txt').write_text(line,encoding='utf8')
        size=int(min(w*.063,w*.84/max(1,len(line))))
        filters+=f",drawtext=font='DejaVu Sans Bold':textfile=text.txt:expansion=none:fontsize={size}:fontcolor=white:box=1:boxcolor=0x101117@0.93:boxborderw={w//28}:x=(w-tw)/2:y=h*{zone}-th/2:enable='gte(t,{on-start})*lt(t,{off-start})'"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-n','-ss',str(start),'-i',str(video),'-t',str(end-start),'-map','0:v:0','-map','0:a:0?','-vf',filters,'-af',f'volume={gain/100}','-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(args.output.resolve())],cwd=folder,check=True)
