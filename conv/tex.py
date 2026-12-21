from PIL import Image
import glob,os
T='/home/claude/ext/av/tex/';O='dist/people/'
for l in open('/home/claude/ext/cast.txt'):
    k=l.split()[0]
    def g(n,m='RGB'):
        f=T+k+'__'+n+'.tga'
        return Image.open(f).convert(m) if os.path.exists(f) else None
    for s,sz,q in(('color',1024 if k in('nino',) else 768,84),('normal',512,80)):
        a,b=g('body_'+s),g('head_'+s);W=Image.new('RGB',(sz*2,sz),(128,128,255))
        W.paste(a.resize((sz,sz),3),(0,0)); 
        if b:W.paste(b.resize((sz,sz),3),(sz,0))
        W.save(f'{O}{k}_{s[0]}.jpg',quality=q,optimize=False)
    h=g('opacity_color','RGBA')
    if h:h.resize((512,512),3).save(f'{O}{k}_o.webp',quality=82)
