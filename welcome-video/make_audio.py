import numpy as np, wave
SR=44100; D=6.0; n=int(SR*D); t=np.arange(n)/SR
mix=np.zeros(n)
rng=np.random.default_rng(7)
def add(sig,start,gain=1.0):
    i=int(start*SR); e=min(n,i+len(sig))
    if i<n: mix[i:e]+=sig[:e-i]*gain
def env(L,a=.005,d=.2):
    x=np.arange(L)/SR; return np.minimum(x/a,1)*np.exp(-x/d)
def tone(f,L,kind='saw',d=.2,a=.005):
    x=np.arange(L)/SR; ph=2*np.pi*f*x
    w=np.sin(ph) if kind=='sin' else (2*((f*x)%1)-1)*.6+np.sin(ph)*.4 if kind=='saw' else np.sign(np.sin(ph))*.5
    return w*env(L,a,d)
BPM=128; beat=60/BPM; step=beat/4
midi=lambda m:440*2**((m-69)/12)
# kick on every beat
for b in range(int(D/beat)+1):
    L=int(.25*SR); x=np.arange(L)/SR
    f=45+110*np.exp(-x*28); k=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*11)
    add(k,b*beat,.9)
# offbeat hat + clap on 2,4
for s in range(int(D/step)):
    tt=s*step
    if s%4==2:
        L=int(.06*SR); add(rng.standard_normal(L)*env(L,.001,.015),tt,.18)
    if s%8==4 and tt>0.8:
        L=int(.15*SR); add(rng.standard_normal(L)*env(L,.001,.05),tt,.3)
# chord progression: C - G - Am - F (bass + arp)
prog=[(48,[60,64,67]),(55,[59,62,67]),(57,[60,64,69]),(53,[60,65,69])]
bar=4*beat
for i in range(int(D/bar)+1):
    root,ch=prog[i%4]; tb=i*bar
    for q in range(8):  # eighth bass
        add(tone(midi(root),int(.2*SR),'sin',.12),tb+q*beat/2,.35)
    for s in range(16): # 16th arp
        add(tone(midi(ch[s%3]+12),int(.14*SR),'saw',.07),tb+s*step,.12)
    for m in ch: add(tone(midi(m),int(bar*SR),'sin',1.6,.02),tb,.07)
# SFX synced to visuals
def whoosh(at,L=.5,up=True):
    N=int(L*SR); x=np.arange(N)/SR; nz=rng.standard_normal(N)
    from numpy.fft import rfft,irfft
    sp=rfft(nz); fr=np.fft.rfftfreq(N,1/SR); c=(300+4000*(x/L)) if up else None
    out=nz*np.sin(np.pi*x/L)**2; add(out*.0+irfft(sp*np.exp(-((fr-2500)/1800)**2),N)*np.sin(np.pi*x/L)**2*6,at,.18)
def pop(at,f=700,g=.4):
    L=int(.18*SR); x=np.arange(L)/SR; fr=f*np.exp(-x*12)+250
    add(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-x*22),at,g)
def slam(at):
    L=int(.4*SR); x=np.arange(L)/SR
    k=np.sin(2*np.pi*np.cumsum(60+300*np.exp(-x*25))/SR)*np.exp(-x*9)
    add(k+rng.standard_normal(L)*np.exp(-x*30)*.4,at,.8)
whoosh(0.0,.9)                       # rings burst
for a in (.3,.45,.6,.75,.9,1.0,1.1): pop(a,500+a*300,.2)  # shapes
slam(1.1); slam(1.35)                # สวัสดี / ทุกคน!
pop(1.7,900,.35)                     # hand
whoosh(2.2,.5)                       # sub pill slide
for a in (3.1,3.3,3.5): pop(a,800+(a-3.1)*500,.45)  # chips
whoosh(4.4,.45); slam(4.9)           # exit + ไปลุยกัน
# riser into flash then final sparkle
L=int(1.0*SR); x=np.arange(L)/SR
add(np.sin(2*np.pi*np.cumsum(300+1800*x**2)/SR)*x*.5,4.55,.25)
for i,m in enumerate([84,88,91,96]): add(tone(midi(m),int(.5*SR),'sin',.25),5.55+i*.06,.25)
# master: fade in/out, normalize
mix*=np.minimum(t/.05,1)*np.minimum((D-t)/.3,1)
mix=np.tanh(mix*1.2); mix/=np.abs(mix).max()*1.08
pcm=(mix*32767).astype('<i2')
with wave.open('music.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
