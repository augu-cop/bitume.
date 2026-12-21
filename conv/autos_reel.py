# Ajoute les carrosseries tirées de vraies voitures (OpenX assets, CC-BY 4.0 / MPL-2.0), sans noms ni logos.
# usage : python3 autos_reel.py dossier_vehicules sortie   (ajoute à autos.json/autos.txt existants)
import sys,json,os,base64,numpy as np
sys.argv=[sys.argv[0],'x','x']+sys.argv[1:]
import autos as A
SRC,OUT=sys.argv[3],sys.argv[4];only=sys.argv[5].split(',') if len(sys.argv)>5 else None
A.DEC=True
R={'toyota_corolla_2014':'r_berline','tesla_model3_2017':'r_elec','volvo_v60_polestar_2013':'r_break','audi_q7_2015':'r_gsuv','bmw_x4_2014':'r_suvc','dacia_duster_2010':'r_suv','hyundai_tucson_2015':'r_suv2','mini_countryman_2017':'r_suv3','volvo_ex30_2024':'r_elec2','hyundai_ioniq_5_2022':'r_elec3','mercedes_g_class_2008':'r_4x4','gmc_hummer_2021':'r_pickup','audi_tt_2014_roadster':'r_roadster','mercedes_sl65amg_2008_black':'r_gt','nissan_350z_2003':'r_sport','nissan_skyline_gtr_1989':'r_sport2','honda_prelude_1983':'r_retro','fiat_ducato_2014':'r_fourgon','mercedes_sprinter_2006':'r_fourgon2','iveco_daily_2019':'r_fourgon3','iveco_daily_1982':'r_camion','mazda_titan_1992':'r_camion2','mitsubishi_delica_1986':'r_mono','shacman_x6000_2019':'r_semi'}
PL=['AB-734-CK','DX-219-PL','FN-508-TR','GH-947-VB','CE-163-ZN','BT-852-MW','EK-376-JD','FR-691-QS','DA-405-XH','GV-228-NF','CP-917-RT','BW-340-LG','EH-586-KV','FZ-072-DP','GA-118-HS','EM-602-TB','DL-275-RW','FK-831-NC','CB-449-YJ','GT-560-PE','BN-913-VM','FH-384-KA','EW-726-LS','DZ-057-MR']
H=json.load(open(OUT+'/autos.json'));raw=base64.b64decode(open(OUT+'/autos.txt').read());BUF=[raw]
tg={v for k,v in R.items() if not only or k in only};H=[h for h in H if h['n'] not in tg]
for i,(src,name) in enumerate(R.items()):
    if only and src not in only:continue
    f=f'{SRC}/{src}/{src}.glb';x=json.load(open(f'{SRC}/{src}/{src}.xoma'))
    vd=x['metadata'].get('vehicleClassData') or x.get('vehicleClassData');a=vd['axles'];z=(a['frontAxle']['positionX'],a['rearAxle']['positionX']);mz=sum(z)/2
    print(name,'<',src,flush=True)
    T=A.to_game(A.load(f));T=A.strip_badges(T)
    for t in T:t[3]=[p-np.array([0,0,mz]) for p in t[3]]
    A.finish(T,name,H,BUF,PL[i],((z[0]-z[1])/2,(z[1]-z[0])/2))
    json.dump(H,open(OUT+'/autos.json','w'));open(OUT+'/autos.txt','w').write(base64.b64encode(b''.join(BUF)).decode())
print(len(b''.join(BUF))>>10,'Ko')
open(os.path.dirname(os.path.abspath(__file__))+'/../src/autosmeta.js','w').write('// généré par conv/autos.py et conv/autos_reel.py\nexport const PAL='+json.dumps(A.PAL)+',META='+json.dumps({h['n']:{k:v for k,v in h.items() if k not in('n','g')} for h in H})+';\n')
