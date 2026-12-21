# Convertit les vraies carrosseries (glb) en format compact du jeu. usage: python3 autos.py dossier sortie
import bpy,bmesh,sys,math,json,os,random,base64
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import glob
FONT=(glob.glob('/usr/share/fonts/**/LiberationSansNarrow-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/LiberationSans-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True))[0]
SRC,OUT=sys.argv[1],sys.argv[2]
# id: couleur linéaire, rugosité, métal
PAL=['paint','glass','hl','tl','black_matte','black_plastic','grey_plastic','chrome','satin','steel','mirror','plate_w','plate_b','plate_k','amber','lens_amber','lens_red','white_lamp','tire','rim','rim_black','disc','wood','paint2','seat1','seat2','seat3','screen','lens_clear','livery1','livery2','livery3']
ID={k:i for i,k in enumerate(PAL)}
M={'Body':'paint','Body_Glass':'glass','Black_Matte':'black_matte','Black_Plastic':'black_plastic','Grey_Plastic':'grey_plastic','Chrome':'chrome','Chrome_Satin':'satin','Steel':'steel','Mirror_Glass':'mirror','License_Plate_White':'plate_w','License_Plate_Blue':'plate_b','License_Plate_Black':None,'Lamp_White':'hl','Lamp_Red':'tl','Lamp_Amber':'amber','Lens_Amber':'lens_amber','Lens_Red':'lens_red','Lens_Clear':'lens_clear','Tire':'tire','Steel_Wheel':'rim','Rim_Black':'rim_black','Wood_Trim':'wood','Paint_White':'paint2','Headliner':'grey_plastic','Seat_Fabric':'seat1','Leather_Black':'seat2','Reflector':'satin','Reflector_Red':'lens_red','Lens_Smoked':'black_plastic','Lamp_Amber_Smoked':'amber','Brake_Disc':'disc','Brake_Caliper':'livery2','Metal':'steel','Headlight_Housing':'satin','Taillight_Housing':'lens_red','White_Plastic':'plate_w','Wood':'wood','Interior':'black_plastic','Interior_Panel':'grey_plastic','Rim':'rim','Badge_Red':None,'Badge_White':None,'Logo_Red':None,'Wheel_Badge':None,'Aluminium':'satin','Black_Gloss':'black_plastic','Black_Rubber':'black_matte','Black_Trim':'black_plastic','Body_Alt':'paint','Body_Alt_2':'paint','Body_Mirror':'paint','Body_Plastic':'black_plastic','Caliper':'livery2','Carbon':'black_matte','Chassis_Black':'black_matte','Dark_Metal':'steel','Garnish_Silver':'satin','Glass':'glass','Interior_Grey':'grey_plastic','Lamp_Amber_Clear':'amber','Lamp_Projector':'hl','Lamp_Red_Dark':'tl','Leather_Beige':'seat3','License_Plate_Backing':'black_plastic','License_Plate_Frame':'black_plastic','Light_Grey_Plastic':'grey_plastic','Metal_Dark':'steel','Mirror':'mirror','Pixel_Clear':'lens_clear','Pixel_Trim':'black_plastic','Plastic':'black_plastic','Reflector_Amber':'lens_amber','Rim_Aero':'rim','Rim_Dark':'rim_black','Rim_Gray':'rim','Rim_Machined':'rim','Rim_Metal':'rim','Rim_Plastic':'rim_black','Rim_Steel':'rim','Rim_White':'rim','Wheel_Rim':'rim','Tire_Side':'tire','Tire_Tread':'tire','Trim_Grey':'grey_plastic','White_Matte':'paint2'}
CC={'Mechanical':'black_matte','Glass':'glass','Interior 1':'black_matte','Floormat':'black_matte','Hardware':'satin','Interior 3':'seat1','Interior 2':'black_plastic','Dashboard':'screen','License':None,'Paint 2':'black_plastic','Paint 1':'paint','Panel Sides':'black_plastic','Signallight':'amber','Brakelight':'tl','Headlight':'hl','Mirror':'mirror','Rim1':'rim','Rim2':'rim_black','Brake':'livery2','Disc':'disc','Tire':'tire'}
GL=['paint','glass','hl','tl','dark','cab','w','lens']
REAR=[]
DEC=False
def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def group(mat,cab):
    if cab: return 5
    return {'paint':0,'glass':1,'hl':2,'tl':3,'lens_red':3,'lens_clear':7}.get(mat,4)
def load(f,cc=False):
    clean();bpy.ops.import_scene.gltf(filepath=f);S=[]
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        n=o.name;wh=n.startswith('Wheel');cab=n.startswith('Interior') or n.startswith('Steering_Wheel')
        if cc and n[:5]=='Mesh_':
            if n!='Mesh_93':continue
            wh=True
        if cc:
            if wh and n not in('Mesh_93','WheelRearLRim','WheelRearLBrakeDisc'): continue
            if n in('License Plate','Engine') : continue
            if n.startswith('Interior') and any(k in n for k in('Pedal','Emblem')): continue
        elif wh and n!='Wheel_0_0': continue
        if DEC and not cc:
            if n.startswith('Brake_Caliper'):continue
            t=sum(len(p.vertices)-2 for p in o.data.polygons)
            bud=8000 if n in('Body','Exterior_Static') else 1500 if n.startswith('Interior') else 1800 if wh else 300 if n.startswith('Steering') else 550 if n.startswith('Door') else 900 if n.startswith('Lamp_Housing') or n.startswith('Frontlights') else 250 if n.startswith('Mirror') else 700 if n=='Body_Glass' else 10**6 if n.startswith('Light_') or n.startswith('License') else 900
            if t>bud:
                bpy.context.view_layer.objects.active=o;m=o.modifiers.new('d','DECIMATE');m.ratio=bud/t;m.use_collapse_triangulate=True
        if not cc and n.startswith('Light_License'): continue
        bpy.context.view_layer.objects.active=o
        if cc:
            t=sum(len(p.vertices)-2 for p in o.data.polygons);R=.02 if 'Wipers' in n and 'Base' not in n else .3 if wh else .24 if 'Body' in n else .16
            if 'Rim' in n:R=.22
            if t*R<60:R=min(1,60/t)
            m=o.modifiers.new('d','DECIMATE');m.ratio=R;m.use_collapse_triangulate=True
        dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();W=o.matrix_world;N=W.to_3x3().inverted().transposed()
        co=[W@v.co for v in me.vertices];cn=me.corner_normals;mats=[ (s.material.name if s.material else 'None') for s in o.material_slots]
        for t in me.loop_triangles:
            k=mats[t.material_index] if mats else 'None'
            if cc:
                m=next((v for q,v in CC.items() if k.startswith(q)),'black_plastic')
                if k.startswith('Interior 3') or k.startswith('Interior 2') or k.startswith('Panel'):cab2=True
                else:cab2=cab
                if n=='Mesh_93':m='tire'
            else:
                k=k.split('.')[0];m=M.get(k,'black_plastic');cab2=cab
                if cab and m=='black_matte':m='seat2'
            if m is None: continue
            S.append((n,6 if wh else group(m,cab2),ID[m],[co[i] for i in t.vertices],[(N@Vector(cn[l].vector)).normalized() for l in t.loops]))
        e.to_mesh_clear()
    return S
def strip_badges(T):
    """retire les logos : petits îlots plats, centrés, à l'avant et à l'arrière (toutes matières sauf peinture, vitres, feux, plaques)"""
    keep={ID[k] for k in('glass','hl','tl','plate_w','plate_b','plate_k','lens_red','lens_clear','lens_amber','amber','tire','rim','rim_black','disc')}
    C=[i for i,t in enumerate(T) if t[2] not in keep and t[1]!=6]
    if not C:return T
    zs=[p[2] for t in T for p in t[3]];z0,z1=min(zs),max(zs);L=z1-z0
    par={}
    def f(a):
        while par.setdefault(a,a)!=a:par[a]=par[par[a]];a=par[a]
        return a
    key=lambda p:(round(float(p[0]),3),round(float(p[1]),3),round(float(p[2]),3))
    for i in C:
        k=[key(p) for p in T[i][3]];r=f(k[0])
        for q in k[1:]:par[f(q)]=r
    G={}
    for i in C:G.setdefault(f(key(T[i][3][0])),[]).append(i)
    drop=set()
    for g,I in G.items():
        P=np.array([p for i in I for p in T[i][3]]);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;sz=hi-lo
        if sz[0]<.42 and sz[1]<.3 and sz[2]<.2 and abs(c[0])<.12 and not any(T[i][0].startswith('License') for i in I) and (c[2]>z1-L*.14 or c[2]<z0+L*.14) and len(I)>6:drop.update(I)
    sm={ID[k] for k in('chrome','satin','steel','black_matte','grey_plastic','mirror')}
    for i,t in enumerate(T):
        if t[1]==6 or t[2] not in sm or t[0].startswith('License'):continue
        P=np.array(t[3]);c=P.mean(0);ar=np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]))/2
        if abs(c[0])<.11 and (ar<3e-4 or (ar<.004 and max(abs(P[:,0]))<.12 and t[2] in (ID['chrome'],ID['satin']))) and (c[2]>z1-L*.1 or c[2]<z0+L*.1) and .35<c[1]<1.6:drop.add(i)
    print('  logos retirés :',len(drop),'triangles',flush=True)
    return [t for i,t in enumerate(T) if i not in drop]
def to_game(S,flip=False):
    R=[]
    for n,g,m,P,Q in S:
        f=(lambda v:(v.x,v.z,-v.y)) if flip else (lambda v:(v.y,v.z,v.x))
        R.append([n,g,m,[np.array(f(v)) for v in P],[np.array(f(v)) for v in Q]])
    return R
def bb(T):
    A=np.array([p for t in T for p in t[3]]);return A.min(0),A.max(0)
def text(s,h):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=1;c.resolution_u=1;F_=bpy.data.fonts.get('B_') or bpy.data.fonts.load(FONT);F_.name='B_';c.font=F_;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();dg.update();me=o.evaluated_get(dg).to_mesh();me.calc_loop_triangles();v=np.array([x.co[:] for x in me.vertices]);hh=np.ptp(v[:,1]);v[:,:2]-=(v[:,:2].max(0)+v[:,:2].min(0))/2;v*=h/hh;r=[[v[i] for i in t.vertices] for t in me.loop_triangles];return r
def clip(T,ax,val,keep_greater,sel=lambda t:True):
    """coupe les triangles au plan ; renvoie (gardé, retiré)"""
    A,B=[],[]
    for t in T:
        if not sel(t):A.append(t);continue
        d=[(p[ax]-val)*(1 if keep_greater else -1) for p in t[3]]
        if min(d)>=0:A.append(t);continue
        if max(d)<=0:B.append(t);continue
        for side,out in((1,A),(-1,B)):
            P,N=[],[]
            for i in range(3):
                j=(i+1)%3
                if d[i]*side>=0:P.append(t[3][i]);N.append(t[4][i])
                if d[i]*d[j]<0:
                    u=d[i]/(d[i]-d[j]);P.append(t[3][i]+(t[3][j]-t[3][i])*u);n=t[4][i]+(t[4][j]-t[4][i])*u;N.append(n/(np.linalg.norm(n)+1e-9))
            for k in range(1,len(P)-1):out.append([t[0],t[1],t[2],[P[0],P[k],P[k+1]],[N[0],N[k],N[k+1]]])
    return A,B
def quadbox(T,x0,x1,y0,y1,z0,z1,m,g=4,r=.02,name='add'):
    """boîte aux arêtes cassées"""
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    if r:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=2,affect='EDGES',profile=.5)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.normal_update()
    for f in bm.faces:
        P=[np.array(v.co[:]) for v in f.verts];N=[np.array(v.normal[:]) if r and min(abs(c) for c in f.normal)>1e-3 else np.array(f.normal[:]) for v in f.verts];T.append([name,g,ID[m],P,N])
    bm.free()
def plates(T,s):
    for rear in(0,1):
        W=[t for t in T if t[0].startswith('License_Plate') and t[2]==ID['plate_w'] and (t[3][0][2]<0)==bool(rear)]
        if not W:continue
        lo,hi=bb(W);c=(lo+hi)/2;n=np.mean([t[4][0] for t in W if abs(t[4][0][2])>.5 and (t[4][0][2]<0)==bool(rear)],axis=0);n/=np.linalg.norm(n);up=np.array([0,1.,0]);ex=np.cross(up,n);ex/=np.linalg.norm(ex);ey=np.cross(n,ex)
        zf=max((p-c)@n for t in W for p in t[3]);h=(hi[1]-lo[1])*.5;G=text(s,h);w=max(abs(p[0]) for t in G for p in t);k=min(1,(hi[0]-lo[0])*.36/w)
        for t in G:T.append(['plq',4,ID['plate_k'],[c+ex*p[0]*k+ey*p[1]+n*(zf+.002) for p in t],[n]*3])
def ao(T,off=0,n=40,maxd=1.1):
    V,F=[],[]
    for t in T:
        if t[1]==1 or isinstance(t[1],str) or t[2]==ID['lens_clear']:continue
        b=len(V);V+= [tuple(p) for p in t[3]];F.append((b,b+1,b+2))
    b=len(V);V+=[(-6,0,-9),(6,0,-9),(6,0,9),(-6,0,9)];F+=[(b,b+2,b+1),(b,b+3,b+2)]
    B=BVHTree.FromPolygons(V,F);rd=random.Random(4);D=[]
    for i in range(n):
        z=(i+.5)/n;a=i*2.399963;r=math.sqrt(1-z*z);D.append((r*math.cos(a),r*math.sin(a),z))
    C={}
    for t in T:
        A=[]
        for p,q in zip(t[3],t[4]):
            k=(round(p[0],3),round(p[1],3),round(p[2],3),round(q[0],1),round(q[1],1),round(q[2],1))
            if k not in C:
                N=Vector(q);N.normalize();X=N.orthogonal().normalized();Y=N.cross(X);o=Vector(p)+N*.012;s=w=0
                for d in D:
                    v=X*d[0]+Y*d[1]+N*d[2];w+=d[2];h=B.ray_cast(o,v,maxd)
                    s+=d[2]*(1 if h[0] is None else min(1,(h[3]/maxd))**1.0*.75)
                C[k]=s/w
            A.append(C[k])
        t.append(A)
def allege(T,n,g):
    """réduit un lot de triangles à n faces"""
    if not T:return []
    me=bpy.data.meshes.new('l');V={};F=[];K=[]
    for t in T:
        ix=[V.setdefault(tuple(round(float(x),3) for x in p),len(V)) for p in t[3]]
        if len(set(ix))==3:F.append(ix);K.append(t[2])
    me.from_pydata(list(V),[],F);ks=sorted(set(K))
    for k in ks:me.materials.append(bpy.data.materials.new('k'))
    for f,k in zip(me.polygons,K):f.material_index=ks.index(k);f.use_smooth=True
    me.update();A=me.attributes.new('ao','FLOAT','POINT');ao_=[0]*len(V);c=[0]*len(V)
    for t in T:
        for p,a in zip(t[3],t[5]):
            i=V[tuple(round(float(x),3) for x in p)];ao_[i]+=a;c[i]+=1
    for i in range(len(V)):A.data[i].value=ao_[i]/max(1,c[i])
    o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);m=o.modifiers.new('d','DECIMATE');m.ratio=min(1,n/len(F));m.use_collapse_triangulate=True
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);q=e.to_mesh();q.calc_loop_triangles();B=q.attributes['ao'].data;R=[]
    vn=q.vertex_normals
    for t in q.loop_triangles:
        fn=np.array(t.normal[:]);N=[np.array(vn[i].vector[:]) for i in t.vertices];N=[a if a@fn>.6 else fn for a in N]
        R.append(['lo',g,ks[t.material_index],[np.array(q.vertices[i].co[:]) for i in t.vertices],N,[B[i].value for i in t.vertices]])
    return R
def emit(T,name,H,BUF,info):
    """écrit les groupes"""
    G={}
    for t in T:G.setdefault(t[1],[]).append(t)
    e={'n':name,**info,'g':{}}
    for g,L in sorted(G.items(),key=str):
        mp={};P,Q,I=[],[],[]
        for t in L:
            ix=[]
            for p,q,a in zip(t[3],t[4],t[5]):
                k=tuple(int(round(x*5000)) for x in p)+tuple(int(round(max(-1,min(1,x))*127)) for x in q)+(t[2],int(round(a*255)))
                i=mp.get(k)
                if i is None:
                    for kk in((0,0,0),):pass
                    i=mp[k]=len(P);P.append(k[:3]);Q.append((k[3]&255,k[4]&255,k[5]&255,k[6],k[7]))
                ix.append(i)
            if len(set(ix))==3:I.append(ix)
        n=len(P);pa=np.array(P,np.int16);qa=np.array(Q,np.uint8);ia=np.array(I,np.uint16).reshape(-1);assert n<65536
        o=sum(len(b) for b in BUF);raw=pa.T.tobytes()+qa.T.tobytes()+ia.tobytes()
        if len(raw)%2:raw+=b'\0'
        BUF.append(raw);e['g'][g if isinstance(g,str) else GL[g]]=[o,n,len(ia)]
    H.append(e);print(name,{k:v[2]//3 for k,v in e['g'].items()},{k:v for k,v in info.items()},flush=True)
def finish(T,name,H,BUF,plate,wz=None,doao=True,extra={}):
    """centre, roues, plaques"""
    W=[t for t in T if t[1]==6];B=[t for t in T if t[1]!=6];lo,hi=bb(W);wc=(lo+hi)/2;r=(hi[1]-lo[1])/2
    if plate:plates(B,plate)
    mz=(wz[0]+wz[1])/2 if wz else 0;wb=(wz[0]-wz[1])/2 if wz else abs(wc[2])
    for t in B:t[3]=[p-np.array([0,0,mz]) for p in t[3]]
    # roue recentrée, face extérieure vers +x
    s=1 if wc[0]>0 else -1
    for t in W:
        t[3]=[p-wc for p in t[3]]
        if s<0:t[3]=[p*np.array([-1,1,-1]) for p in t[3]];t[4]=[q*np.array([-1,1,-1]) for q in t[4]]
    ao(W,n=24,maxd=.25)
    # occlusion de la caisse avec les roues en place
    ext=[]
    ao(B)
    sw=[t for t in B if t[0].startswith('Steering_Wheel') or t[0].startswith('InteriorSteeringWheel')];sl,sh=bb(sw) if sw else (np.array([.35,.9,.3]),)*2;extra=dict(extra,sw=[round(float(x),3) for x in (sl+sh)/2]);lo,hi=bb([t for t in B if not isinstance(t[1],str)]);bl,bh=bb([t for t in B if t[1]==0]);seat=[t for t in B if t[1]==5]
    if name=='bus':
        B=allege([t for t in B if t[1]==0],10500,0)+allege([t for t in B if t[1]==1],700,1)+allege([t for t in B if t[1]==5],3000,5)+[t for t in B if t[1] in(2,3)]+[t for t in B if t[1]==4 and t[0]=='dec']+allege([t for t in B if t[1]==4 and t[0]!='dec'],8000,4)
    LO=allege([t for t in B if t[1]==0],900,'plo')+allege([t for t in B if t[1] in(2,3,4)],900,'lo')
    emit(W+B+LO,name,H,BUF,dict(L=round(float(hi[2]-lo[2]),3),z0=round(float(lo[2]),3),z1=round(float(hi[2]),3),W=round(float(bh[0]-bl[0]),3),wb=round(wb,3),tr=round(float(abs(wc[0])),3),r=round(float(r),4),top=round(float(hi[1]),3),**extra))

def plane(T,f,sel=lambda t:True):
    """coupe par f(p)>=0 ; renvoie (gardé f<0, retiré)"""
    K,R=[],[]
    for t in T:
        if not sel(t):K.append(t);continue
        d=[f(p) for p in t[3]]
        if max(d)<=0:K.append(t);continue
        if min(d)>=0:R.append(t);continue
        for sd,out in((-1,K),(1,R)):
            P,N=[],[]
            for i in range(3):
                j=(i+1)%3
                if d[i]*sd>=0:P.append(t[3][i]);N.append(t[4][i])
                if d[i]*d[j]<0:
                    u=d[i]/(d[i]-d[j]);P.append(t[3][i]+(t[3][j]-t[3][i])*u);n=t[4][i]+(t[4][j]-t[4][i])*u;N.append(n/(np.linalg.norm(n)+1e-9))
            for k in range(1,len(P)-1):out.append([t[0],t[1],t[2],[P[0],P[k],P[k+1]],[N[0],N[k],N[k+1]]])
    return K,R
def retire(T,fs,sel):
    """retire l'intersection des demi-espaces"""
    keep,cur=plane(T,fs[0],sel)
    for f in fs[1:]:
        k,cur=plane(cur,f);keep+=k
    return keep
def decal(T,s,h,g,m,y,z,off=.006,hood=None):
    """texte projeté sur les flancs, ou sur le capot"""
    V,F=[],[]
    for t in T:
        if t[1] in(0,1):b=len(V);V+=[tuple(p) for p in t[3]];F.append((b,b+1,b+2))
    B=BVHTree.FromPolygons(V,F);G=text(s,h);O=[]
    def sub(t,n=0):
        if n<3 and max(np.linalg.norm(t[i][:2]-t[(i+1)%3][:2]) for i in range(3))>.07:
            i=max(range(3),key=lambda i:np.linalg.norm(t[i][:2]-t[(i+1)%3][:2]));a,b,c=t[i],t[(i+1)%3],t[(i+2)%3];m=(a+b)/2;return sub([a,m,c],n+1)+sub([m,b,c],n+1)
        return [t]
    G=[q for t in G for q in sub(t)]
    for sd in((0,) if hood else (1,-1)):
        for t in G:
            P,N=[],[]
            for p in t:
                o,d=((Vector((p[0],3,z-p[1]*hood)),Vector((0,-1,0))) if hood else (Vector((3*sd,y+p[1],z-p[0]*sd)),Vector((-sd,0,0))))
                if hood:o=Vector((-p[0] if hood<0 else p[0],3,z-p[1]*hood))
                h_=B.ray_cast(o,d)
                if h_[0] is None:break
                n=h_[1] if h_[1].dot(d)<0 else -h_[1];P.append(np.array(h_[0]+n*off));N.append(np.array(n))
            if len(P)==3 and max(abs(P[0]-P[1]).max(),abs(P[0]-P[2]).max())<.2:
                c=np.cross(P[1]-P[0],P[2]-P[0])
                if c@N[0]<0:P=[P[0],P[2],P[1]];N=[N[0],N[2],N[1]]
                O.append(['dec',g,ID[m],P,N])
    return O
def panneau(T,s,h,g,m,c,n,ex,k=1):
    """texte plat"""
    c,n,ex=map(np.array,(c,n,ex));ey=np.cross(n,ex)
    for t in text(s,h):T.append(['dec',g,ID[m],[c+ex*p[0]*k+ey*p[1]+n*.014 for p in t],[n*1.]*3])
def cabrio(T):
    ext=lambda t:t[1] not in(5,6)
    A=lambda p:p[1]-(.90-.055*p[2]);z0,y0,z1,y1=.72,.90,-.03,1.275
    n=np.array([y1-y0,-(z1-z0)]);n/=np.linalg.norm(n) # normale (z,y) vers l'avant/haut
    B=lambda p:-((p[2]-z0)*n[0]+(p[1]-y0)*n[1])-.075;C=lambda p:p[2]+1.42
    T=retire(T,[A,B,C],ext);T=retire(T,[lambda p:p[1]-1.17,lambda p:.17-p[2]],ext);T=retire(T,[lambda p:p[1]-1.10,lambda p:.35-p[2]],lambda t:t[1]==5)
    quadbox(T,-.54,.54,1.15,1.185,.13,.19,'black_plastic',r=.012)
    for i in range(4):quadbox(T,-.56+.012*i,.56-.012*i,.93+.035*i,.985+.035*i,-1.46+.03*i,-1.02-.03*i,'black_matte',r=.024)
    for s in(-1,1):quadbox(T,min(s*.60,s*.655),max(s*.60,s*.655),.885,.93,-1.05,.62,'black_plastic',r=.012)
    quadbox(T,-.6,.6,.45,.9,-1.12,-1.06,'seat2',g=5,r=.02)
    return T
def pickup(T):
    ext=lambda t:t[1]!=6
    Z=-.47;T=retire(T,[lambda p:p[1]-1.075,lambda p:Z-p[2]],ext);T=[t for t in T if not(t[1]==5 and np.mean([p[2] for p in t[3]])<Z)]
    T=retire(T,[lambda p:p[1]-.62,lambda p:Z-.04-p[2],lambda p:.60-abs(p[0]),lambda p:p[2]+1.86],lambda t:t[1]==4)
    quadbox(T,-.70,.70,1.0,1.28,Z-.03,Z+.02,'paint',g=0,r=.012);quadbox(T,-.70,.70,1.60,1.70,Z-.03,Z+.02,'paint',g=0,r=.012)
    for s in(-1,1):quadbox(T,min(s*.56,s*.70),max(s*.56,s*.70),1.2,1.66,Z-.03,Z+.02,'paint',g=0,r=.012)
    quadbox(T,-.57,.57,1.27,1.61,Z-.012,Z-.004,'glass',g=1,r=0)
    quadbox(T,-.66,.66,.70,.735,-1.94,Z-.03,'black_plastic',r=.008)
    for i in range(9):quadbox(T,-.6+i*.15-.02,-.6+i*.15+.02,.735,.75,-1.92,Z-.06,'black_matte',r=0)
    for s in(-1,1):quadbox(T,min(s*.655,s*.675),max(s*.655,s*.675),.72,1.07,-1.94,Z-.03,'black_plastic',r=.004);quadbox(T,min(s*.645,s*.735),max(s*.645,s*.735),1.065,1.095,-1.97,Z-.03,'black_plastic',r=.012)
    quadbox(T,-.70,.70,.72,1.095,-1.985,-1.94,'paint',g=0,r=.012);quadbox(T,-.655,.655,.72,1.07,Z-.06,Z-.03,'black_plastic',r=.006)
    return T
def camion(T):
    Z=.40;T=retire(T,[lambda p:Z-p[2],lambda p:p[1]+1],lambda t:t[1]!=6)
    W=.98;quadbox(T,-.93,.93,.55,1.86,Z-.02,Z+.03,'paint',g=0,r=.02)
    for s in(-1,1):
        quadbox(T,min(s*.36,s*.46),max(s*.36,s*.46),.50,.66,-2.9,Z,'black_plastic',r=.01)
        quadbox(T,min(s*.97,s*1.0),max(s*.97,s*1.0),.36,.62,-.95,.2,'satin',r=.01)
        quadbox(T,min(s*.60,s*.98),max(s*.60,s*.98),.70,.74,-2.02,-1.12,'black_matte',r=.015)
        for z in(-1.12,-2.02):quadbox(T,min(s*.62,s*.98),max(s*.62,s*.98),.42,.73,z-.015,z+.015,'black_matte',r=.005)
        for z in(-.2,-1.1,-2.0,-2.8):quadbox(T,min(s*1.005,s*1.03),max(s*1.005,s*1.03),.86,.90,z-.05,z+.05,'amber',r=.008)
    quadbox(T,-1.0,1.0,.80,.95,-2.98,.30,'satin',r=.015);quadbox(T,-1.0,1.0,.94,2.62,-2.97,.29,'livery3',r=.03)
    for s in(-1,1):
        for z in(-2.96,.28):quadbox(T,min(s*.965,s*1.02),max(s*.965,s*1.02),.82,2.64,z-.035,z+.035,'satin',r=.012)
        quadbox(T,min(s*.965,s*1.02),max(s*.965,s*1.02),2.59,2.65,-2.99,.31,'satin',r=.012)
        for i in range(1,8):quadbox(T,min(s*1.0,s*1.008),max(s*1.0,s*1.008),.96,2.6,.28-i*.405-.008,.28-i*.405+.008,'grey_plastic',r=0)
        quadbox(T,min(s*.01,s*.96),max(s*.01,s*.96),.97,2.57,-3.0,-2.965,'livery3',r=.012)
        for x in(.22,.74):quadbox(T,s*x-.015,s*x+.015,1.0,2.54,-3.03,-3.0,'steel',r=.006)
        for y in(1.2,1.75,2.3):quadbox(T,min(s*.90,s*1.0),max(s*.90,s*1.0),y-.03,y+.03,-3.015,-2.99,'steel',r=.005)
        quadbox(T,min(s*.70,s*.94),max(s*.70,s*.94),.62,.74,-3.0,-2.95,'black_plastic',r=.01);quadbox(T,min(s*.71,s*.83),max(s*.71,s*.83),.635,.725,-3.012,-2.99,'tl',g=3,r=.008);quadbox(T,min(s*.84,s*.93),max(s*.84,s*.93),.635,.725,-3.012,-2.99,'amber',r=.008)
    quadbox(T,-.92,.92,.40,.50,-2.98,-2.92,'satin',r=.015);quadbox(T,-.26,.26,.60,.72,-3.005,-2.99,'plate_w',r=.004);panneau(T,'GK-482-BN',.075,4,'plate_k',(0,.66,-3.005),(0,0,-1),(-1,0,0))
    quadbox(T,-.8,.8,1.88,2.45,.32,.75,'paint',g=0,r=.14)
    return T
def extras(n,T):
    """livrées : groupes activés selon le véhicule"""
    if n in('sport4','hatch5'):
        g='police';T+=decal(T,'POLICE',.13,g,'livery3',.585 if n=='sport4' else .58,-.25);T+=decal(T,'POLICE',.15,g,'livery1',0,1.45 if n=='sport4' else 1.5,hood=1)
        y=1.37 if n=='sport4' else 1.455;quadbox(T,-.58,.58,y-.02,y+.035,-.30,-.10,'black_plastic',g=g,r=.015)
    if n=='familiale':
        y=1.415;quadbox(T,-.30,.30,y-.02,y+.015,-.26,-.08,'black_plastic',g='taxi',r=.01);quadbox(T,-.27,.27,y+.01,y+.15,-.225,-.115,'livery3',g='taxi',r=.03)
        for s in(1,-1):panneau(T,'TAXI PARISIEN',.05,'taxi','livery2',(0,y+.08,-.17+s*.056),(0,0,s),(s,0,0))
        T+=decal(T,'24H/24',.055,'taxi','livery3',.62,.5)
    if n=='van':
        T+=decal(T,'AMBULANCE',.2,'ambulance','livery1',1.32,-.75);T+=decal(T,'SAMU',.26,'ambulance','livery2',1.60,-1.1);T+=decal(T,'15',.2,'ambulance','livery2',1.6,-1.95)
    return T
def bus(Wv):
    """autobus urbain : caisse creusée par booléens, vitres, portes, intérieur"""
    T=[];bpy.ops.wm.read_factory_settings(use_empty=True)
    def cube(x0,x1,y0,y1,z0,z1,r=0,seg=3):
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts:v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
        if r:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=seg,affect='EDGES',profile=.5)
        me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o);return o
    def cyl(z,r):
        bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=28,radius1=r,radius2=r,depth=3)
        for v in bm.verts:x,y,q=v.co;v.co=Vector((q,y+.48,z-x))
        me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o);return o
    W_,H0,H1,F,R_=1.25,.30,2.98,5.35,-5.35;body=cube(-W_,W_,H0,H1,R_,F,.13,4);cut=[cube(-W_+.07,W_-.07,.62,H1-.10,R_+.10,F-.10)]
    wb=2.95;cut+=[cyl(wb,.60),cyl(-wb,.60)]
    win=[];dz=[(4.05,5.15),(.55,1.95),(-1.95,-.55)] # portes côté droit (-x)
    for i in range(8):
        a=-5.0+i*1.16;win.append((a,a+1.08))
    for a,b in win:
        for s_ in(1,-1):
            if s_<0 and any(b>d0-.05 and a<d1+.05 for d0,d1 in dz):continue
            cut.append(cube(min(s_*1.1,s_*1.4),max(s_*1.1,s_*1.4),1.22,2.42,a,b,0))
    cut.append(cube(1.1,1.4,1.22,2.42,4.36,5.0,0))
    for a,b in dz:cut.append(cube(-1.4,-1.1,.40,2.45,a,b,0))
    cut.append(cube(-1.12,1.12,1.02,2.38,F-.2,F+.2,0));cut.append(cube(-.95,.95,1.40,2.35,R_-.2,R_+.2,0))
    for c in cut:
        m=body.modifiers.new('b','BOOLEAN');m.operation='DIFFERENCE';m.object=c;m.solver='EXACT'
    dg=bpy.context.evaluated_depsgraph_get();me=body.evaluated_get(dg).to_mesh();me.calc_loop_triangles();cn=me.corner_normals
    for t in me.loop_triangles:
        P=[np.array(me.vertices[i].co[:]) for i in t.vertices];n=np.array(t.normal[:]);c=sum(P)/3
        inn=abs(c[0])<W_-.065 and c[2]<F-.09 and c[2]>R_+.09 and c[1]>.6 and not(abs(n[1])>.9 and c[1]>2.95)
        arch=any(abs(math.hypot(c[2]-z,c[1]-.48)-.6)<.05 for z in(wb,-wb)) and abs(n[0])<.5
        bev=sum(abs(x)>.02 for x in n)>1 and not inn
        N=[n]*3
        if bev and not arch:
            N=[]
            for p in P:
                q=np.array([p[0]-np.clip(p[0],-W_+.13,W_-.13),p[1]-np.clip(p[1],H0+.13,H1-.13),p[2]-np.clip(p[2],R_+.13,F-.13)]);l=np.linalg.norm(q);N.append(q/l if l>.05 else n)
        g,m=(5,'grey_plastic') if inn else(4,'black_matte') if arch else(0,'paint');T.append(['bus',g,ID[m],P,N])
    a_,b_=plane(T,lambda p:p[1]-.95,lambda t:t[1]==0);T[:]=a_+b_
    for y_ in(.62,1.2,2.44,2.84):
        a_,b_=plane(T,lambda p:p[1]-y_,lambda t:t[1]==0);T[:]=a_+b_
    for z_ in np.arange(-4.8,5.2,.6):
        a_,b_=plane(T,lambda p:p[2]-z_,lambda t:t[1]==0);T[:]=a_+b_
    Q=lambda *a,**k:quadbox(T,*a,**k);S=lambda s_,a,b:(min(s_*a,s_*b),max(s_*a,s_*b))
    for a,b in win:
        for s_ in(1,-1):
            if s_<0 and any(b>d0-.05 and a<d1+.05 for d0,d1 in dz):continue
            x=S(s_,1.222,1.228);Q(*x,1.22,2.42,a,b,'glass',g=1,r=0);x=S(s_,1.2,1.256)
            for y in(1.21,2.40):Q(*x,y,y+.035,a-.02,b+.02,'black_plastic',r=.006)
            for z in(a-.03,b-.005):Q(*x,1.21,2.43,z,z+.035,'black_plastic',r=.006)
            Q(*S(s_,1.215,1.24),2.06,2.085,a,b,'black_plastic',r=0)
    Q(1.222,1.228,1.22,2.42,4.36,5.0,'glass',g=1,r=0)
    for a,b in dz:
        m_=(a+b)/2
        for u,v in((a,m_),(m_,b)):
            Q(-1.232,-1.226,.5,2.40,u+.05,v-.05,'glass',g=1,r=0)
            for z in(u,v-.05):Q(-1.25,-1.21,.40,2.45,z,z+.05,'black_plastic',r=.01)
            for y in(.40,1.25,2.38):Q(-1.25,-1.21,y,y+.07,u,v,'black_plastic',r=.01)
    Q(-1.12,1.12,1.02,2.38,F-.035,F-.028,'glass',g=1,r=0);Q(-.95,.95,1.40,2.35,R_+.03,R_+.036,'glass',g=1,r=0)
    for x in(-1.14,1.10):Q(x,x+.04,1.0,2.40,F-.05,F+.006,'black_plastic',r=.01)
    for y in(1.0,2.36):Q(-1.14,1.14,y,y+.04,F-.05,F+.006,'black_plastic',r=.01)
    Q(-1.0,1.0,2.46,2.80,F-.02,F+.006,'screen',r=.01);panneau(T,'24  GARE DE LYON',.17,4,'amber',(0,2.63,F+.018),(0,0,1),(1,0,0))
    Q(1.24,1.254,2.50,2.76,1.6,3.6,'screen',r=.004);panneau(T,'24 GARE DE LYON',.12,4,'amber',(1.255,2.63,2.6),(1,0,0),(0,0,-1));Q(-1.254,-1.24,2.50,2.76,2.2,3.9,'screen',r=.004);panneau(T,'24 GARE DE LYON',.11,4,'amber',(-1.255,2.63,3.05),(-1,0,0),(0,0,1))
    Q(-.45,.45,2.46,2.76,R_-.006,R_+.02,'screen',r=.01);panneau(T,'24',.2,4,'amber',(0,2.61,R_-.007),(0,0,-1),(-1,0,0))
    Q(-1.12,1.12,.34,.60,F-.06,F+.045,'black_plastic',r=.03);Q(-1.12,1.12,.34,.60,R_-.045,R_+.06,'black_plastic',r=.03)
    for s_ in(1,-1):
        Q(*S(s_,.70,1.13),.66,.90,F-.05,F+.012,'black_plastic',r=.03);Q(*S(s_,.74,.90),.70,.86,F-.02,F+.022,'hl',g=2,r=.03);Q(*S(s_,.92,1.04),.70,.86,F-.02,F+.022,'hl',g=2,r=.03);Q(*S(s_,1.055,1.12),.70,.86,F-.02,F+.02,'amber',r=.015)
        for k,(y,m,g) in enumerate(((.78,'tl',3),(.95,'tl',3),(1.12,'amber',4),(1.27,'white_lamp',4))):Q(*S(s_,1.0,1.14),y,y+.14,R_-.016,R_+.02,m,g=g,r=.03)
        # rétroviseurs en antenne
        Q(*S(s_,1.18,1.24),2.36,2.42,F-.06,F+.30,'black_plastic',r=.02);Q(*S(s_,1.14,1.34),1.92,2.38,F+.22,F+.31,'black_plastic',r=.035);Q(*S(s_,1.165,1.315),1.96,2.34,F+.212,F+.22,'mirror',r=0)
        Q(*S(s_,1.248,1.262),.94,.965,R_+.2,F-.2,'black_plastic',r=0)
        for z in(-4.6,-1.4,1.6,4.6):Q(*S(s_,1.25,1.265),.72,.76,z-.05,z+.05,'amber',r=.004)
    for z in(-3.4,1.6):Q(-.75,.75,2.96,3.16,z-.95,z+.95,'plate_w',r=.06)
    Q(-.6,.6,1.0,1.32,R_-.012,R_,'black_plastic',r=0)
    for i in range(7):Q(-.58,.58,1.02+i*.042,1.035+i*.042,R_-.025,R_-.01,'grey_plastic',r=0)
    for z in(F+.05,):
        Q(-.26,.26,.41,.52,F+.045,F+.052,'plate_w',r=0);panneau(T,'GL-924-TP',.075,4,'plate_k',(0,.465,F+.052),(0,0,1),(1,0,0))
    Q(-.26,.26,.64,.75,R_-.02,R_,'plate_w',r=0);panneau(T,'GL-924-TP',.075,4,'plate_k',(0,.695,R_-.02),(0,0,-1),(-1,0,0))
    # intérieur
    Q(-1.18,1.18,.60,.64,R_+.1,F-.1,'grey_plastic',g=5,r=0)
    for z in(-4.6,-3.7,-2.6,-.2,.7,2.3,3.2):
        for x in(-.85,-.42,.42,.85):
            if x<0 and any(d0-.3<z<d1+.3 for d0,d1 in dz):continue
            Q(x-.19,x+.19,1.02,1.10,z-.2,z+.22,'seat1',g=5,r=.03);Q(x-.19,x+.19,1.08,1.66,z-.24,z-.17,'seat1',g=5,r=.03);Q(x-.03,x+.03,.64,1.02,z-.05,z+.05,'black_plastic',g=5,r=0)
    for z in(-3.2,-1.25,.2,1.25,2.8,4.0):
        for x in(-.25,.25):Q(x-.016,x+.016,.64,2.88,z-.016,z+.016,'lens_amber',g=5,r=0)
    for x in(-.25,.25):Q(x-.014,x+.014,2.5,2.53,-4.6,4.2,'lens_amber',g=5,r=0)
    Q(.35,1.1,.64,1.16,4.55,5.1,'black_plastic',g=5,r=.05);Q(.45,.95,1.0,1.12,3.85,4.3,'seat2',g=5,r=.04);Q(.45,.95,1.1,1.8,3.78,3.88,'seat2',g=5,r=.04);Q(.25,.29,.64,1.9,3.7,4.5,'black_plastic',g=5,r=0)
    # face avant et arrière galbées
    ends=lambda t:t[1]!=6 and max(abs(p[2]) for p in t[3])>4.3
    for x_ in(-1.12,-.95,-.7,-.35,0,.35,.7,.95,1.12):
        a_,b_=plane(T,lambda p:p[0]-x_,ends);T[:]=a_+b_
    for y_ in(.7,1.1,1.5,1.9,2.3,2.6,2.8):
        a_,b_=plane(T,lambda p:p[1]-y_,ends);T[:]=a_+b_
    def galbe(p):
        q=np.array(p,float);z=q[2]
        if z>4.3:
            k=(z-4.3)/1.05;q[2]-=k*k*(.30*abs(q[0]/1.25)**3.2+.20*max(0,(q[1]-.95)/2)**1.6);q[0]*=1-.035*k*k
        elif z<-4.5:
            k=(-4.5-z)/.85;q[2]+=k*k*(.14*abs(q[0]/1.25)**4+.07*max(0,(q[1]-1)/2)**2)
        return q
    for t in T:
        if t[1]==6 or not ends(t):continue
        P=[galbe(p) for p in t[3]];N=[]
        for p,n in zip(t[3],t[4]):
            # normale transportée par la déformation
            u=np.cross(n,[0,1.,0]) if abs(n[1])<.9 else np.cross(n,[1.,0,0]);u/=np.linalg.norm(u);v=np.cross(n,u);e=.01;a=(galbe(p+u*e)-galbe(p-u*e));b=(galbe(p+v*e)-galbe(p-v*e));m=np.cross(a,b);m/=np.linalg.norm(m)+1e-12;N.append(m if m@n>0 else -m)
        t[3]=P;t[4]=N
    k=.48/.35
    for t in Wv:T.append([t[0],6,t[2],[np.array([p[0]*1.15+np.sign(p[0])*(1.06-.83*1.15),p[1]*k,(p[2]-1.568)*k+wb]) for p in t[3]],t[4]])
    sw=[];quadbox(sw,.45,.95,1.28,1.32,4.35,4.7,'black_plastic',g=5,r=.01,name='Steering_Wheel');T+=sw
    return T
if __name__=='__main__':
    H,BUF=[],[];X=lambda n:json.load(open(f'{SRC}/g/generic_{n}.xoma'))['metadata']['vehicleClassData']['axles']
    PL=['AB-734-CK','DX-219-PL','FN-508-TR','GH-947-VB','CE-163-ZN','BT-852-MW','EK-376-JD','FR-691-QS','DA-405-XH','GV-228-NF','CP-917-RT','BW-340-LG','EH-586-KV','FZ-072-DP']
    N=['compact_2007','hatchback_2007','hatchback_2011','sedan_1990','sedan_1991','sedan_1994','sedan_1995','sedan_1998','sedan_1999','sedan_2003','suv_1965','van_1992','wagon_1980']
    K=dict(zip(N,['micro','hatch3','hatch5','longue','coupe','familiale','deux','limousine','sport4','cantik','jeep','van','break']))
    only=sys.argv[3].split(',') if len(sys.argv)>3 else None
    for i,n in enumerate(N):
        if only and K[n] not in only:continue
        a=X(n);z=(a['frontAxle']['positionX'],a['rearAxle']['positionX']);mz=sum(z)/2;T=to_game(load(f'{SRC}/g/generic_{n}.glb'))
        for t in T:
            if t[1]!=6:t[3]=[p-np.array([0,0,mz]) for p in t[3]]
            else:t[3]=[p-np.array([0,0,mz]) for p in t[3]]
        hw=((z[0]-z[1])/2,(z[1]-z[0])/2);cp=lambda:[[t[0],t[1],t[2],list(t[3]),list(t[4])] for t in T];V={'deux':('cabrio',cabrio),'jeep':('pickup',pickup),'van':('camion',camion)}.get(K[n]);U=cp() if V else None
        finish(extras(K[n],T),K[n],H,BUF,PL[i],hw)
        if K[n]=='van':WV=[[t[0],t[1],t[2],list(t[3]),list(t[4])] for t in U if t[1]==6];finish(bus(WV),'bus',H,BUF,None,(2.95,-2.95))
        if V:finish(V[1](U),V[0],H,BUF,PL[-i] if V[0]!='camion' else PL[i],hw)
    if not only or 'concept' in only:
        T=to_game(load(f'{SRC}/cc.glb',True),True)
        finish(T,'concept',H,BUF,None,(1.485,-1.31))
    import pathlib;pathlib.Path(OUT).mkdir(parents=True,exist_ok=True)
    json.dump(H,open(OUT+'/autos.json','w'));raw=b''.join(BUF);open(OUT+'/autos.txt','w').write(base64.b64encode(raw).decode());print(len(raw)>>10,'Ko');open(os.path.dirname(os.path.abspath(__file__))+'/../src/autosmeta.js','w').write('// généré par conv/autos.py\nexport const PAL='+json.dumps(PAL)+',META='+json.dumps({h['n']:{k:v for k,v in h.items() if k not in('n','g')} for h in H})+';\n')
