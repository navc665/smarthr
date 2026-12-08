"""Put sceneN.jpg (stills) and/or sceneN.mp4 (animated clips, any size, >=1s) in the images dir; mp4 wins.
Assemble the 15s vertical TikTok clip from scene1..5.jpg (+ English captions, music/ambience).
Usage: python3 build.py [images_dir] [out.mp4]"""
import subprocess, sys, os, numpy as np, wave
IMG=sys.argv[1] if len(sys.argv)>1 else 'scenes'; OUT=sys.argv[2] if len(sys.argv)>2 else 'hello-pattaya-tiktok.mp4'
FPS=30; DUR=3.35; XF=0.4
CAPS=["Swam all this way... please be worth it.","Wait. Is that... PATTAYA?!","Okay, the beach is BUSY. And I love it.","Grilled seafood?! I forgot I was tired.","Best swim of my life. Hello Pattaya!"]
FONT='/usr/share/fonts/truetype/inter/Inter-Bold.ttf'
if not os.path.exists(FONT):
    FONT=subprocess.check_output(['fc-match','-f','%{file}','Inter:bold']).decode()
frames=int(DUR*FPS)
os.makedirs('tmp',exist_ok=True)
for i,c in enumerate(CAPS):
    zin = i%2==0
    z = f"1+0.14*on/{frames}" if zin else f"1.14-0.14*on/{frames}"
    import textwrap
    dts=''
    for k,l in enumerate(textwrap.wrap(c,20)):
        t=l.replace("'","\u2019").replace(":","\\:")
        dts+=(f"drawtext=fontfile={FONT}:text='{t}':fontsize=76:fontcolor=white:borderw=7:bordercolor=black@0.85:"
              f"x=(w-text_w)/2:y=h-560+{k}*100:alpha='min(1,(t-0.3)/0.3)',")
    mp4=f'{IMG}/scene{i+1}.mp4'
    if os.path.exists(mp4):   # real animated clip: fit to 9:16, trim/loop to DUR, add captions
        vf=("scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"+dts+f"fps={FPS},format=yuv420p")
        cmd=['ffmpeg','-y','-loglevel','error','-stream_loop','-1','-i',mp4,'-vf',vf,'-t',str(DUR),'-an','-c:v','libx264','-crf','18',f'tmp/c{i}.mp4']
    else:                     # still image: Ken Burns zoom
        vf=(f"scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,"
            f"zoompan=z='{z}':x='(iw-iw/zoom)/2+({(-1)**i}*40*on/{frames})':y='(ih-ih/zoom)/2':d={frames}:s=1080x1920:fps={FPS},"
            + dts + "format=yuv420p")
        cmd=['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'{IMG}/scene{i+1}.jpg','-vf',vf,'-t',str(DUR),'-r',str(FPS),'-c:v','libx264','-crf','18',f'tmp/c{i}.mp4']
    subprocess.run(cmd,check=True)
# crossfade chain
inputs=sum([['-i',f'tmp/c{i}.mp4'] for i in range(5)],[])
fc=''; prev='[0:v]'; off=DUR-XF
for i in range(1,5):
    fc+=f"{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.2f}[v{i}];"; prev=f'[v{i}]'; off+=DUR-XF
fc=fc.rstrip(';')
total=5*DUR-4*XF
# audio: waves + crowd + upbeat music
SR=44100;n=int(SR*total);t=np.arange(n)/SR;rng=np.random.default_rng(3)
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
waves=lp(rng.standard_normal(n),60)*(0.6+0.4*np.sin(2*np.pi*t/5.5))*6*np.clip(1-(t-total*.35)/(total*.5),.2,1)
crowd=lp(rng.standard_normal(n),12)*np.clip((t-total*.35)/3,0,1)*2.2
mus=np.zeros(n);beat=60/118
prog=[(48,[60,64,67]),(55,[59,62,67]),(57,[60,64,69]),(53,[60,65,69])]
m2f=lambda m:440*2**((m-69)/12)
for b in range(int(total/beat)+1):
    L=int(.22*SR);x=np.arange(L)/SR;k=np.sin(2*np.pi*np.cumsum(48+100*np.exp(-x*28))/SR)*np.exp(-x*11)
    i=int(b*beat*SR);e=min(n,i+L)
    if i<n:mus[i:e]+=k[:e-i]*.5
for s in range(int(total/(beat/2))):
    bar=int(s*beat/2/(beat*4));ch=prog[bar%4][1];f=m2f(ch[s%3]+12);L=int(.2*SR);x=np.arange(L)/SR
    w=np.sin(2*np.pi*f*x)*np.exp(-x*14)*.12;i=int(s*beat/2*SR);e=min(n,i+L)
    if i<n:mus[i:e]+=w[:e-i]
mix=waves*.5+crowd*.35+mus*.7;mix*=np.minimum(t/.3,1)*np.minimum((total-t)/.6,1)
mix=np.tanh(mix);mix/=np.abs(mix).max()*1.1
with wave.open('tmp/a.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-loglevel','error',*inputs,'-i','tmp/a.wav','-filter_complex',fc,'-map',prev,'-map','5:a','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('done',OUT,total)
