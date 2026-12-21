# Sculptures : modèles CC0 (Poly Haven, OpenGameArt) allégés + lion couché modelé. python3 statues.py assets/dl sortie
import bpy,bmesh,sys,math,json,random,glob,base64
import numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
SRC,OUT=sys.argv[1],sys.argv[2]
def new():bpy.ops.wm.read_factory_settings(use_empty=True)
def tris(o,rot=None):
    dg=bpy.context.evaluated_depsgraph_get();dg.update();e=o.evaluated_get(dg);me=e.to_mesh();W=(rot or Matrix())@o.matrix_world;v=np.array([(W@x.co)[:] for x in me.vertices]);me.calc_loop_triangles();f=np.array([t.vertices[:] for t in me.loop_triangles]);e.to_mesh_clear();return v,f
def mesh(v,f,n='m'):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(x) for x in v],[],[tuple(int(i) for i in x) for x in f]);me.update();o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
def weld(v,f,d):
    o=mesh(v,f);m=o.modifiers.new('w','WELD');m.merge_threshold=d;return tris(o)
def dec(v,f,n):
    if len(f)<=n:return v,f
    o=mesh(v,f);m=o.modifiers.new('d','DECIMATE');m.ratio=n/len(f);m.use_collapse_triangulate=True;return tris(o)
def normals(v,f):
    a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=np.zeros_like(v)
    for i in range(3):np.add.at(n,f[:,i],a)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def ao(v,f,n,R):
    B=BVHTree.FromPolygons([tuple(x) for x in v],[tuple(int(i) for i in x) for x in f]);D=[]
    for i in range(48):
        z=(i+.5)/48;a=i*2.399963;r=math.sqrt(1-z*z);D.append((r*math.cos(a),r*math.sin(a),z))
    o=[]
    for p,q in zip(v,n):
        N=Vector(q).normalized();X=N.orthogonal().normalized();Y=N.cross(X);P=Vector(p)+N*R*.02;s=w=0
        for d in D:
            h=B.ray_cast(P,X*d[0]+Y*d[1]+N*d[2],R);w+=d[2];s+=d[2]*(1 if h[0] is None else .6*h[3]/R)
        o.append(s/w)
    return np.array(o)
CUT=.2
H={};BUF=[]
def emit(name,v,f,R=.35,lo=700,hi=9000):
    """hauteur 1, posé au sol, centré ; y vers le haut, face vers +z"""
    v=np.array(v,float);v=np.stack([v[:,0],v[:,2],-v[:,1]],1);a,b=v.min(0),v.max(0);h=b[1]-a[1];v=(v-[(a[0]+b[0])/2,a[1],(a[2]+b[2])/2])/h;L=[]
    for k in(hi,lo):
        w,g=dec(v,f,k);n=normals(w,g);A=ao(w,g,n,R);off=sum(map(len,BUF));raw=np.round(w.T*12000).astype(np.int16).tobytes()+np.round(n.T*127).astype(np.int8).tobytes()+np.round(A*255).astype(np.uint8).tobytes()+g.astype(np.uint16).tobytes();raw+=b'\0'*(len(raw)%2);BUF.append(raw);L.append([off,len(w),len(g)*3]);assert len(w)<65535
    H[name]={'l':L,'w':round(float((b[0]-a[0])/h),3),'d':round(float((b[2]-a[2])/h),3)};print(name,H[name],abs(np.round(v*12000)).max(),flush=True)
def ph(n,keep=None,z=0):
    new();bpy.ops.import_scene.gltf(filepath=f'{SRC}/{n}/1k/{n}_1k.gltf');o=[o for o in bpy.data.objects if o.type=='MESH'][0]
    if keep is not None:
        bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[x for x in bm.faces if x.material_index not in keep],context='FACES');bm.to_mesh(o.data);bm.free()
    v,f=tris(o,Matrix.Rotation(z,4,'Z'));s=np.ptp(v[:,2]);return weld(v,f,s*1e-4)
if __name__=='__main__':
    v,f=ph('gothic_statue');emit('dame',v,f)
    v,f=ph('horse_statue_01',[0]);emit('cheval',v,f)
    v,f=ph('marble_bust_01');emit('buste',v,f,hi=5000)
    LV,LF=ph('lion_head');emit('tete_lion',LV,LF,hi=7000)
    new();bpy.ops.wm.open_mainfile(filepath=glob.glob(SRC+'/medieval-statue/**/*.blend',recursive=True)[0]);o=bpy.data.objects['Innansorra']
    for m in o.modifiers:m.levels=1 if len(o.data.polygons)<9000 else 0
    v,f=tris(o);new();v,f=weld(v,f,1e-4);emit('deesse',v,f,hi=14000)
    new();bpy.ops.wm.open_mainfile(filepath=SRC+'/angel-trophy/angelstatue.blend');o=bpy.data.objects['Cylinder'];v,f=tris(o);np.save('/tmp/ange_v.npy',v);np.save('/tmp/ange_f.npy',f)
    zc=float(sys.argv[3]) if len(sys.argv)>3 else 0
    if zc:
        keep=[i for i,t in enumerate(f) if v[t][:,2].min()>zc-1e-6];f=f[keep];u,iv=np.unique(f,return_inverse=True);v=v[u];f=iv.reshape(-1,3)
        new();v,f=weld(v,f,1e-3);o=mesh(v,f);m=o.modifiers.new('s','SUBSURF');m.levels=2;m.use_creases=False;v,f=tris(o,Matrix.Rotation(-math.pi/2,4,'Z'));emit('genie',v,f,hi=7000)
    # lion couché : corps en volumes fondus, tête sculptée
    new();mb=bpy.data.metaballs.new('l');mb.resolution=.045;mb.threshold=.35;ob=bpy.data.objects.new('l',mb);bpy.context.scene.collection.objects.link(ob)
    def el(x,y,z,a,b,c,r=1):
        e=mb.elements.new(type='ELLIPSOID');e.co=(x,y,z);k=1.55;e.radius=k;e.size_x,e.size_y,e.size_z=a/1,b/1,c/1;e.stiffness=3
    def seg(p,q,r0,r1,n=7):
        for i in range(n):
            t=i/(n-1);r=r0+(r1-r0)*t;e=mb.elements.new(type='BALL');e.co=[p[j]+(q[j]-p[j])*t for j in range(3)];e.radius=r*1.12;e.stiffness=3
    seg((.55,0,.78),(-.95,0,.62),.50,.42,9);seg((.7,0,.95),(.95,0,1.35),.50,.48,4)
    for s_ in(1,-1):
        seg((.62,.30*s_,.62),(.75,.34*s_,.24),.27,.19,4);seg((.75,.34*s_,.20),(1.50,.33*s_,.17),.18,.15,7);seg((1.56,.33*s_,.15),(1.72,.33*s_,.13),.17,.14,3)
        for q in(-.09,0,.09):seg((1.72,.33*s_+q,.11),(1.80,.33*s_+q,.09),.065,.055,2)
        seg((-.85,.34*s_,.56),(-.62,.48*s_,.36),.36,.27,4);seg((-.62,.52*s_,.22),(-1.1,.56*s_,.16),.16,.12,9);seg((-1.1,.58*s_,.13),(-.35,.62*s_,.12),.12,.12,14);seg((-.32,.62*s_,.12),(-.18,.62*s_,.10),.14,.11,3)
    T_=[(-1.35,0,.55),(-1.55,.12,.32),(-1.5,.42,.16),(-1.15,.72,.12),(-.7,.82,.12),(-.45,.84,.13)]
    for a_,b_ in zip(T_,T_[1:]):seg(a_,b_,.085,.08,11)
    seg((-.42,.84,.13),(-.22,.84,.12),.12,.07,3)
    bpy.context.view_layer.update();v,f=tris(ob)
    rd=np.random.RandomState(2);n_=normals(v,f)
    # muscles et pelage : relief fin
    g_=lambda p,k:np.sin(p[:,0]*k+np.sin(p[:,2]*k*.7)*1.3)*np.sin(p[:,1]*k*1.1+1)*np.sin(p[:,2]*k*.9+2)
    mane=np.clip((v[:,0]-.35)/.3,0,1)*np.clip((v[:,2]-.55)/.3,0,1);v=v+n_*(g_(v,9)*.010+mane*np.abs(np.sin(np.arctan2(v[:,1],v[:,2]-1.1)*13+v[:,0]*1.2))*.03)[:,None]
    hv,hf=LV.copy(),LF;a,b=hv.min(0),hv.max(0);cut=a[2]+(b[2]-a[2])*CUT;k_=[i for i,t in enumerate(hf) if hv[t][:,2].min()>cut];hf=hf[k_];u,iv=np.unique(hf,return_inverse=True);hv=hv[u];hf=iv.reshape(-1,3)
    c=(hv.min(0)+hv.max(0))/2;hv=(hv-c)*(1.28/np.ptp(hv[:,2]));hv=np.stack([-hv[:,1],hv[:,0],hv[:,2]],1)+[1.22,0,1.36]
    V_=np.vstack([v,hv]);F_=np.vstack([f,hf+len(v)]);V_=np.stack([V_[:,1]*1.0,-V_[:,0],V_[:,2]],1);emit('lion',V_,F_,R=.3,hi=15000)
    json.dump(H,open(OUT+'/statues.json','w'));raw=b''.join(BUF);open(OUT+'/statues.txt','w').write(base64.b64encode(raw).decode());print(len(raw)>>10,'Ko')
