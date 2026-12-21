import json,math,random
from shapely.geometry import *
from shapely.ops import unary_union,polygonize,nearest_points
from shapely import affinity,set_precision
from shapely.strtree import STRtree
random.seed(75); SC=1/4.5
def P(lon,lat): return ((lon-2.345)*73240*SC, -(lat-48.858)*111200*SC)
T=dict(etoile=(2.2950,48.8738),concorde=(2.3212,48.8656),rpce=(2.3105,48.8690),madeleine=(2.3245,48.8700),opera=(2.3317,48.8708),augustin=(2.3190,48.8755),stlazare=(2.3250,48.8757),
drouot=(2.3390,48.8720),pstdenis=(2.3525,48.8693),republique=(2.3638,48.8674),calvaire=(2.3665,48.8630),bastille=(2.3692,48.8532),nation=(2.3960,48.8484),italie=(2.3555,48.8312),
denfert=(2.3324,48.8339),montparnasse=(2.3212,48.8422),portroyal=(2.3370,48.8400),gobelins=(2.3525,48.8375),austerlitz=(2.3635,48.8436),clichy=(2.3275,48.8837),pigalle=(2.3374,48.8822),
barbes=(2.3495,48.8838),chapelle=(2.3595,48.8844),stalingrad=(2.3690,48.8841),fabien=(2.3705,48.8777),belleville=(2.3767,48.8722),menil=(2.3835,48.8667),lachaise=(2.3870,48.8630),
phaug=(2.3905,48.8580),monceau=(2.3092,48.8805),ternes=(2.2985,48.8782),villiers=(2.3157,48.8813),troca=(2.2872,48.8630),alma=(2.3010,48.8652),ecolemil=(2.3065,48.8549),
cambronne=(2.3030,48.8475),pasteur=(2.3128,48.8428),lamotte=(2.2985,48.8488),birh=(2.2893,48.8539),odeon=(2.3390,48.8522),stmichel=(2.3440,48.8528),stgermain=(2.3335,48.8540),solferino=(2.3230,48.8583),
sevresb=(2.3265,48.8513),duroc=(2.3165,48.8470),luxrer=(2.3400,48.8462),maubert=(2.3485,48.8500),jussieu=(2.3550,48.8460),chatelet=(2.3475,48.8580),hdv=(2.3515,48.8568),stpaul=(2.3610,48.8552),
palaisroyal=(2.3365,48.8625),gareest=(2.3580,48.8768),garenord=(2.3555,48.8800),cadet=(2.3440,48.8760),eboue=(2.3960,48.8397),bercy=(2.3800,48.8400),garelyon=(2.3735,48.8448),
pmaillot=(2.2825,48.8780),pchamp=(2.2925,48.8855),pclichy=(2.3135,48.8945),pstouen=(2.3290,48.8980),pclign=(2.3445,48.8985),pchapelle=(2.3595,48.8988),pvillette=(2.3860,48.8985),ppantin=(2.3950,48.8890),
plilas=(2.4065,48.8770),pbagnolet=(2.4090,48.8645),pmontreuil=(2.4110,48.8535),pvincennes=(2.4120,48.8470),pdoree=(2.4060,48.8350),pcharenton=(2.4000,48.8315),pivry=(2.3695,48.8210),pitalie=(2.3600,48.8190),
pgentilly=(2.3445,48.8190),porleans=(2.3255,48.8230),pvanves=(2.3055,48.8275),pversailles=(2.2880,48.8325),psevres=(2.2765,48.8335),pstcloud=(2.2570,48.8380),pauteuil=(2.2580,48.8480),pmuette=(2.2665,48.8620),pdauphine=(2.2770,48.8712),
gambetta=(2.3985,48.8650),jourdain=(2.3893,48.8752),jules=(2.3445,48.8925),lamarck=(2.3385,48.8897),crimee=(2.3770,48.8908),convention=(2.2965,48.8372),felixf=(2.2915,48.8425),commerce=(2.2938,48.8450),
alesia=(2.3270,48.8282),tolbiac=(2.3573,48.8262),bnf=(2.3765,48.8300),glaciere=(2.3435,48.8312),mirabeauN=(2.2740,48.8480),eglauteuil=(2.2690,48.8472),muette=(2.2740,48.8581),passy=(2.2858,48.8575),hugo=(2.2858,48.8698),
bourse=(2.3412,48.8689),arts=(2.3565,48.8657),oberkampf=(2.3685,48.8648),voltaire=(2.3800,48.8578),ledru=(2.3761,48.8513),faidherbe=(2.3840,48.8502),varenne=(2.3150,48.8565),invtour=(2.3130,48.8545),wagram=(2.3045,48.8838),pereire=(2.2978,48.8848),rome=(2.3217,48.8823),trinite=(2.3318,48.8765),notredamel=(2.3382,48.8768),
chateaudun=(2.3390,48.8760),blanche=(2.3325,48.8838),chrouge=(2.3565,48.8705),magenta=(2.3530,48.8805),parmentier=(2.3745,48.8652),goncourt=(2.3708,48.8700),buttes=(2.3815,48.8785),danube=(2.3935,48.8815),pelleport=(2.4015,48.8685),maraichers=(2.4060,48.8527),avron=(2.3983,48.8517),
picpus=(2.4010,48.8452),dugom=(2.3905,48.8390),corvisart=(2.3505,48.8298),maisonb=(2.3580,48.8225),plaisance=(2.3138,48.8318),pernety=(2.3184,48.8341),gaite=(2.3225,48.8385),vaugirard=(2.3010,48.8395),charlesmichels=(2.2858,48.8466),javel=(2.2780,48.8460),balard=(2.2785,48.8365),dupleix=(2.2935,48.8505),boulainv=(2.2750,48.8530),exelmans=(2.2598,48.8425),
champsmid=(2.3030,48.8714),marxd=(2.3480,48.8905),simplon=(2.3477,48.8942),guymoq=(2.3275,48.8928),brochant=(2.3200,48.8906),flandre=(2.3820,48.8950),botzaris=(2.3890,48.8795),laumiere=(2.3795,48.8850),monge=(2.3522,48.8427),pantheon=(2.3462,48.8462),censier=(2.3516,48.8405),vavin=(2.3290,48.8421),raspail=(2.3305,48.8390),sebasto=(2.3505,48.8650),etmarcel=(2.3490,48.8637),rambuteau=(2.3533,48.8612),vosges=(2.3655,48.8556),hallesw=(2.3430,48.8620),victoires=(2.3411,48.8657),pyram=(2.3335,48.8660),vendome=(2.3295,48.8675),pasdeux=(2.3100,48.8610))
A="""Champs-Élysées|etoile champsmid rpce concorde|14
Rue de Rivoli|concorde palaisroyal chatelet hdv stpaul bastille|10
Bd Haussmann|etoile:2.3030,48.8746 augustin opera:2.3325,48.8735 drouot|9
Av. de Friedland|etoile 2.3030,48.8746|9
Grands Boulevards|concorde madeleine opera drouot pstdenis republique|11
Bd du Temple|republique calvaire bastille|10
Bd Voltaire|republique oberkampf voltaire nation|10
Av. de la République|republique parmentier menil|8
Bd de Magenta|republique chrouge:2.3578,48.8725 gareest:2.3565,48.8768 barbes|10
Bd de Sébastopol|chatelet etmarcel sebasto pstdenis|10
Bd de Strasbourg|pstdenis gareest|9
Rue La Fayette|opera cadet garenord:2.3572,48.8790 stalingrad|9
Av. Jean-Jaurès|stalingrad laumiere ppantin|9
Av. de Flandre|stalingrad crimee flandre pvillette|9
Bd de Clichy|clichy blanche pigalle barbes chapelle stalingrad|10
Bd de la Villette|stalingrad fabien belleville|10
Bd de Ménilmontant|belleville menil lachaise phaug nation|10
Bd de Courcelles|etoile:2.2990,48.8765 ternes monceau villiers rome clichy|10
Av. de Wagram|etoile ternes wagram pereire:2.3055,48.8870|9
Av. des Ternes|ternes pmaillot|8
Av. de la Grande-Armée|etoile pmaillot|11
Av. Foch|etoile pdauphine|13
Av. Victor-Hugo|etoile hugo muette:2.2780,48.8640 pmuette|9
Av. Kléber|etoile troca|9
Av. d'Iéna|etoile 2.2960,48.8660 alma|8
Av. Marceau|etoile alma|8
Av. Montaigne|rpce alma|8
Bd Malesherbes|madeleine augustin villiers wagram:2.3090,48.8865 2.3060,48.8895|9
Rue d'Amsterdam|stlazare clichy|7
Gare Saint-Lazare|augustin stlazare trinite chateaudun cadet|8
Rue Blanche|opera trinite blanche|7
Av. de Clichy|clichy 2.3230,48.8880 pclichy|9
Av. de Saint-Ouen|2.3265,48.8872 guymoq pstouen|8
Rue Caulaincourt|clichy lamarck jules|7
Bd Barbès|barbes marxd simplon pclign|9
Rue Ordener|guymoq jules marxd 2.3595,48.8915|7
Rue de la Chapelle|chapelle 2.3595,48.8915 pchapelle|9
Rue de Crimée|2.3595,48.8915 crimee laumiere botzaris|7
Rue des Pyrénées|jourdain gambetta 2.4005,48.8575 maraichers 2.4075,48.8478|8
Rue de Belleville|belleville jourdain plilas|8
Av. Simon-Bolivar|fabien buttes jourdain|7
Av. Gambetta|lachaise gambetta pelleport plilas|8
Rue de Bagnolet|phaug 2.4005,48.8600 pbagnolet|7
Rue d'Avron|nation avron maraichers pmontreuil|8
Cours de Vincennes|nation pvincennes|11
Av. Daumesnil|bastille ledru:2.3740,48.8490 2.3860,48.8435 eboue pdoree|9
Fbg Saint-Antoine|bastille ledru faidherbe nation|8
Bd Diderot|garelyon 2.3860,48.8468 nation|9
Bd de Bercy|bercy dugom eboue picpus nation|8
Rue de Lyon|bastille garelyon|8
Rue de Charonne|bastille voltaire phaug|7
Rue de Turbigo|chatelet:2.3455,48.8618 arts republique|7
Rue du Louvre|2.3408,48.8595 hallesw victoires bourse drouot|7
Av. de l'Opéra|palaisroyal pyram opera|9
Rue de la Paix|vendome opera|7
Rue Saint-Honoré|concorde:2.3250,48.8665 vendome pyram hallesw|6
Rue Réaumur|bourse sebasto arts|8
Rue Beaubourg|hdv rambuteau arts|6
Rue de Turenne|stpaul vosges calvaire|6
Faubourg du Temple|republique goncourt belleville|7
Av. Parmentier|goncourt parmentier voltaire|7
Bd Saint-Germain|2.3190,48.8612 solferino stgermain odeon maubert 2.3567,48.8492|10
Bd Saint-Michel|stmichel luxrer portroyal|10
Bd Raspail|solferino:2.3262,48.8555 sevresb vavin raspail denfert|9
Bd du Montparnasse|duroc montparnasse vavin portroyal|10
Bd de Port-Royal|portroyal gobelins|9
Bd Saint-Marcel|gobelins austerlitz|9
Bd de l'Hôpital|austerlitz italie|10
Av. des Gobelins|gobelins italie|9
Av. d'Italie|italie tolbiac maisonb pitalie|10
Av. de Choisy|italie 2.3625,48.8245 pivry|8
Bd Auguste-Blanqui|italie corvisart glaciere denfert|9
Rue de Tolbiac|bnf tolbiac 2.3440,48.8262 alesia|8
Bd Vincent-Auriol|italie 2.3680,48.8345 2.3735,48.8372|9
Av. du Général-Leclerc|denfert alesia porleans|9
Av. du Maine|montparnasse gaite alesia|9
Rue d'Alésia|alesia plaisance vaugirard:2.3020,48.8345 convention|8
Rue de la Convention|convention 2.2860,48.8420 javel|8
Bd Pasteur|duroc:2.3100,48.8455 pasteur montparnasse|8
Bd Garibaldi|pasteur cambronne lamotte birh|9
Rue de Vaugirard|odeon:2.3340,48.8490 2.3250,48.8455 pasteur vaugirard convention pversailles|8
Rue Lecourbe|pasteur 2.3040,48.8420 felixf balard|8
Av. Émile-Zola|lamotte commerce charlesmichels javel|8
Av. Félix-Faure|commerce felixf balard|7
Av. de la Motte-Picquet|lamotte ecolemil invtour:2.3120,48.8580|8
Av. Bosquet|ecolemil 2.3025,48.8610|8
Bd des Invalides|duroc invtour:2.3158,48.8535 varenne 2.3150,48.8610|9
Av. de Breteuil|2.3128,48.8535 2.3100,48.8455|9
Rue de Sèvres|duroc sevresb stgermain|7
Rue de Rennes|montparnasse stgermain|9
Rue de Grenelle|ecolemil varenne solferino|6
Rue Soufflot|luxrer pantheon monge|7
Rue Monge|maubert monge censier gobelins|8
Rue des Écoles|odeon maubert:2.3475,48.8490 jussieu austerlitz:2.3590,48.8465|7
Av. Georges-Mandel|troca pmuette|9
Rue de Passy|troca passy muette pmuette:2.2690,48.8580|7
Av. Mozart|muette boulainv eglauteuil pauteuil|8
Bd Exelmans|2.2665,48.8395 exelmans pauteuil|8
Av. de Versailles|mirabeauN 2.2665,48.8395 pstcloud|8
Rue de Rome|stlazare rome 2.3180,48.8858 wagram:2.3090,48.8865|7
Rue des Martyrs|chateaudun pigalle|6
Rue du Simplon|lamarck simplon|6
Rue Championnet|guymoq simplon|6
Rue Custine|jules barbes|6
Bd Macdonald|flandre ppantin|7
Rue Manin|laumiere buttes fabien|7
Rue d'Alésia est|2.3440,48.8262 corvisart|7
Rue de Patay|bnf 2.3680,48.8265 pivry|7
Av. Ledru-Rollin|ledru voltaire|7
Rue du Commerce|lamotte dupleix charlesmichels|6
Bd des Maréchaux|pmaillot pchamp 2.3030,48.8912 pclichy pstouen pclign pchapelle pvillette 2.3925,48.8940 ppantin danube:2.4010,48.8840 plilas pbagnolet pmontreuil pvincennes pdoree pcharenton 2.3925,48.8285|11
Bd Masséna|2.3790,48.8245 pivry pitalie pgentilly porleans pvanves pversailles psevres 2.2705,48.8375|11
Bd Murat|2.2640,48.8365 pstcloud pauteuil pmuette pdauphine pmaillot|11
Pont de Tolbiac|bnf 2.3832,48.8345 dugom|8
Pont de Bercy|2.3735,48.8372 bercy|9
Pont Charles-de-Gaulle|austerlitz:2.3672,48.8418 garelyon|8
Pont de Sully|2.3567,48.8492 2.3618,48.8516 bastille|8
Pont au Change|stmichel chatelet|9
Pont Notre-Dame|maubert:2.3478,48.8515 hdv|7
Pont Neuf|odeon:2.3395,48.8555 2.3425,48.8586|8
Pont du Carrousel|stgermain:2.3322,48.8572 2.3340,48.8620|7
Pont Royal|solferino:2.3275,48.8580 2.3310,48.8638|7
Pont de la Concorde|2.3190,48.8612 concorde|10
Pont Alexandre-III|2.3135,48.8610 rpce|10
Pont de l'Alma|2.3025,48.8610 alma|9
Pont d'Iéna|2.2945,48.8580 troca|9
Pont de Bir-Hakeim|birh passy|8
Pont de Grenelle|charlesmichels boulainv|8
Pont Mirabeau|javel mirabeauN|8
Pont du Garigliano|balard 2.2665,48.8395|9
Pont National|2.3790,48.8245 2.3925,48.8285|10
Port de Tolbiac|pivry:2.3790,48.8245 bnf 2.3735,48.8372|7"""
def tok(s):
    out=[]
    for k in s.replace(':',' ').split():
        # "nom:coord" : la coordonnée est un point de passage qui REMPLACE ou prolonge
        out.append(P(*map(float,k.split(','))) if ',' in k else P(*T[k]))
    return out
streets=[]
for l in A.split('\n'):
    n,p,w=l.split('|'); pts=[]
    for k in p.split():
        if ':' in k:
            a,b=k.split(':'); q=[P(*T[a]),P(*map(float,b.split(',')))]
            if '|'+a not in l and p.startswith(k) is False: q=[q[1]] if a in('muette','danube','wagram','vaugirard','invtour','austerlitz','ledru') and len(pts) else q
            pts+=q
        else: pts.append(tok(k)[0])
    streets.append((n,LineString(pts),float(w)))
# Seine (axe réel)
S=[(2.4300,48.8120),(2.4050,48.8190),(2.3885,48.8262),(2.3780,48.8360),(2.3690,48.8428),(2.3610,48.8478),(2.3555,48.8517),(2.3490,48.8548),(2.3415,48.8571),(2.3330,48.8592),(2.3250,48.8620),(2.3180,48.8637),(2.3080,48.8637),(2.3005,48.8630),(2.2935,48.8600),(2.2872,48.8553),(2.2800,48.8497),(2.2740,48.8444),(2.2665,48.8372),(2.2560,48.8270),(2.2300,48.8050)]
def smoothl(p,n=2):
    for _ in range(n):
        q=[p[0]]
        for a,b in zip(p,p[1:]): q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q+[p[-1]]
    return p
axis=LineString(smoothl([P(*s) for s in S]))
W=23
cite=Polygon([P(*p) for p in [(2.3408,48.8573),(2.3430,48.8573),(2.3475,48.8560),(2.3517,48.8541),(2.3524,48.8520),(2.3498,48.8520),(2.3445,48.8545),(2.3412,48.8563)]])
stl=Polygon([P(*p) for p in [(2.3538,48.8530),(2.3560,48.8530),(2.3602,48.8507),(2.3590,48.8497),(2.3555,48.8505)]])
river=axis.buffer(W).union(cite.buffer(17)).union(stl.buffer(15)).buffer(6).buffer(-6)
isl=cite.buffer(-1).union(stl.buffer(-2))
# contour réel
d=json.load(open('data/p1.json'));polys=[shape(f['geometry']).buffer(0) for f in d['features']]
city=unary_union([Polygon([P(*c[:2]) for c in g.exterior.coords]) for p in polys for g in getattr(p,'geoms',[p])])
x0,x1=P(2.2515,48)[0],P(2.4165,48)[0]
city=city.intersection(box(x0,-3000,x1,3000))
ring=Polygon([c for k in ['pmaillot','pchamp','pclichy','pstouen','pclign','pchapelle','pvillette','ppantin','plilas','pbagnolet','pmontreuil','pvincennes','pdoree','pcharenton','pivry','pitalie','pgentilly','porleans','pvanves','pversailles','pstcloud','pauteuil','pmuette','pdauphine'] for c in [P(*T[k])]])
land=unary_union([city.intersection(ring.buffer(70)),ring.buffer(62)]).buffer(25).buffer(-50).buffer(25+14).simplify(2)
if land.geom_type!='Polygon': land=max(land.geoms,key=lambda g:g.area)
land=Polygon(land.exterior)
# périphérique côtier
peri=land.buffer(-30).simplify(5)
ls=[(n,g,w,1) for n,g,w in streets]
periL=LineString(peri.exterior.coords); ls.append(('Corniche du Périph\'',periL,9,0))
quay=river.buffer(13).simplify(2.5)
for g in getattr(quay,'geoms',[quay]): ls.append(('Quais de Seine',LineString(g.exterior.coords).intersection(peri),7,1))
# portes -> corniche
for k in T:
    if k[0]=='p' and k in('pmaillot','pchamp','pclichy','pstouen','pclign','pchapelle','pvillette','ppantin','plilas','pbagnolet','pmontreuil','pvincennes','pdoree','pcharenton','pivry','pitalie','pgentilly','porleans','pvanves','pversailles','pstcloud','pauteuil','pmuette','pdauphine'):
        a=Point(P(*T[k]));b=nearest_points(a,periL)[1]
        if a.distance(b)>6: ls.append(('Porte',LineString([a,b]),8,0))
def pg(*c): return Polygon([P(*q) for q in c])
zones=dict(
 champmars=pg((2.2955,48.8592),(2.2925,48.8573),(2.3015,48.8515),(2.3048,48.8537)),
 tuileries=pg((2.3235,48.8652),(2.3222,48.8633),(2.3300,48.8612),(2.3312,48.8631)),
 louvre=pg((2.3316,48.8630),(2.3306,48.8611),(2.3398,48.8588),(2.3404,48.8604)),
 luxembourg=pg((2.3320,48.8478),(2.3330,48.8445),(2.3385,48.8445),(2.3388,48.8480),(2.3360,48.8488)),
 invalides=pg((2.3108,48.8590),(2.3105,48.8545),(2.3145,48.8543),(2.3145,48.8592)),
 plantes=pg((2.3565,48.8452),(2.3555,48.8415),(2.3638,48.8425),(2.3622,48.8452)),
 parcmonceau=pg((2.3062,48.8797),(2.3075,48.8778),(2.3115,48.8785),(2.3112,48.8803)),
 chaumont=pg((2.3800,48.8805),(2.3805,48.8775),(2.3855,48.8768),(2.3868,48.8785),(2.3835,48.8822)),
 perelach=pg((2.3885,48.8632),(2.3900,48.8590),(2.3985,48.8592),(2.3975,48.8640)),
 montsouris=pg((2.3350,48.8240),(2.3355,48.8205),(2.3420,48.8205),(2.3425,48.8238)),
 sacre=pg((2.3408,48.8880),(2.3408,48.8850),(2.3452,48.8850),(2.3452,48.8880)),
 citroen=pg((2.2735,48.8425),(2.2760,48.8395),(2.2785,48.8405),(2.2765,48.8430)),
 villette=pg((2.3865,48.8955),(2.3880,48.8900),(2.3925,48.8895),(2.3925,48.8945)),
 bercyp=pg((2.3810,48.8385),(2.3850,48.8345),(2.3880,48.8355),(2.3845,48.8390)),
 trocadero=pg((2.2880,48.8625),(2.2905,48.8602),(2.2922,48.8612),(2.2898,48.8636)),
 gnord=pg((2.3535,48.8812),(2.3540,48.8798),(2.3560,48.8800),(2.3558,48.8815)),
 montp=pg((2.3205,48.8418),(2.3215,48.8402),(2.3232,48.8408),(2.3222,48.8424)),
 pantheonz=pg((2.3452,48.8468),(2.3453,48.8455),(2.3474,48.8456),(2.3472,48.8470)))
for k,z in zones.items():
    b=z.buffer(2); ls.append(('',LineString(b.exterior.coords).difference(river.buffer(12)),5,0))
parks=unary_union([z.buffer(-3) for z in zones.values()])
# coupe ce qui traverse l'intérieur des parcs (sauf ponts)
L=[]
for n,g,w,r in ls:
    g=g.intersection(peri.buffer(.5)) if n!='Corniche du Périph\'' else g
    g=g.difference(parks)
    for s in getattr(g,'geoms',[g]):
        if s.geom_type=='LineString' and s.length>4: L.append((n,s,w,r))
def noded(L):
    u=set_precision(unary_union([s for _,s,_,_ in L]),.5);return [s for s in getattr(u,'geoms',[u]) if s.geom_type=='LineString']
faces=list(polygonize(noded(L)))
minor=[]
parkz=unary_union([z for z in zones.values()])
def split(f,depth=0):
    if f.area<12500 or depth>7: return
    if parkz.intersection(f).area>.5*f.area or river.intersection(f).area>.3*f.area: return
    mr=f.minimum_rotated_rectangle.exterior.coords; e=[(math.dist(mr[i],mr[i+1]),mr[i],mr[i+1]) for i in range(2)]; e.sort(reverse=True)
    (l,a,b),(l2,_,_)=e
    if l<120: return
    for tr in range(6):
        c=f.centroid if tr==0 else Point(f.centroid.x+random.uniform(-.14,.14)*l,f.centroid.y+random.uniform(-.14,.14)*l)
        an=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2+random.uniform(-.1,.1)
        ln=LineString([(c.x-math.cos(an)*900,c.y-math.sin(an)*900),(c.x+math.cos(an)*900,c.y+math.sin(an)*900)]).intersection(f)
        segs=[s for s in getattr(ln,'geoms',[ln]) if s.length>15]
        if not segs: continue
        s=min(segs,key=lambda s:s.distance(c))
        (x0,y0),(x1,y1)=s.coords[0],s.coords[-1];k=.6/s.length
        s2=LineString([(x0-(x1-x0)*k,y0-(y1-y0)*k),(x1+(x1-x0)*k,y1+(y1-y0)*k)])
        ps=[p for p in polygonize(unary_union([f.exterior,s2]))]
        if len(ps)<2 or min(p.area for p in ps)<1800: continue
        minor.append(('Rue',s2,5.2 if depth else 6,0))
        for p in ps: split(p,depth+1)
        return
for f in faces: split(f)
L+=minor
# graphe
lines=noded(L)
tree=STRtree([s for _,s,_,_ in L])
key=lambda p:(round(p[0],1),round(p[1],1))
nodes={};N=[];E={}
def nid(p):
    k=key(p)
    if k not in nodes: nodes[k]=len(N);N.append(list(p))
    return nodes[k]
for s in lines:
    for a,b in zip(s.coords,s.coords[1:]):
        if key(a)==key(b): continue
        m=Point((a[0]+b[0])/2,(a[1]+b[1])/2); c=[(L[i][2],i) for i in tree.query(m.buffer(2)) if L[i][1].distance(m)<1.3]
        if not c: i=int(tree.nearest(m))
        else: i=max(c)[1]
        A_,B_=nid(a),nid(b); E[(min(A_,B_),max(A_,B_))]=i
# contraction des arêtes courtes
par=list(range(len(N)))
def fd(x):
    while par[x]!=x: par[x]=par[par[x]];x=par[x]
    return x
big=set(nodes.get(key(P(*v)),-1) for v in T.values())
for _ in range(6):
    es=sorted((math.dist(N[fd(a)],N[fd(b)]),a,b) for a,b in E if fd(a)!=fd(b)); ch=0
    for l,a,b in es:
        a,b=fd(a),fd(b)
        if a==b: continue
        l=math.dist(N[a],N[b])
        if l<13:
            if b in big and a not in big: a,b=b,a
            if a not in big: N[a]=[(N[a][0]+N[b][0])/2,(N[a][1]+N[b][1])/2]
            par[b]=a;ch=1
    if not ch: break
E2={}
for (a,b),i in E.items():
    a,b=fd(a),fd(b)
    if a!=b:
        k=(min(a,b),max(a,b)); 
        if k not in E2 or L[E2[k]][2]<L[i][2]: E2[k]=i
# retirer culs-de-sac et composantes isolées
import collections
while 1:
    dg=collections.Counter(x for e in E2 for x in e); dead=[e for e in E2 if dg[e[0]]<2 or dg[e[1]]<2]
    if not dead: break
    for e in dead: del E2[e]
adj=collections.defaultdict(list)
for a,b in E2: adj[a].append(b);adj[b].append(a)
best=set();seen=set()
for s in adj:
    if s in seen: continue
    q=[s];c={s}
    while q:
        for y in adj[q.pop()]:
            if y not in c:c.add(y);q.append(y)
    seen|=c
    if len(c)>len(best):best=c
E2={e:i for e,i in E2.items() if e[0] in best}
used=sorted({x for e in E2 for x in e});ren={x:i for i,x in enumerate(used)}
NN=[[round(N[x][0],1),round(N[x][1],1)] for x in used]
names=sorted({L[i][0] for i in E2.values()});EE=[[ren[a],ren[b],L[i][2],names.index(L[i][0]),L[i][3]] for (a,b),i in E2.items()]
plaza=dict(etoile=(38,17),concorde=(34,11),bastille=(26,9),nation=(34,13),republique=(27,9),italie=(24,9),denfert=(21,7),vendome=(0,0))
pl=[]
for k,(R,r) in plaza.items():
    if R:
        p=P(*T[k]); i=min(range(len(NN)),key=lambda i:math.dist(NN[i],p)); pl.append([i,R,r,k]); print(k,math.dist(NN[i],p))
road=unary_union([LineString([NN[a],NN[b]]).buffer(w,quad_segs=3) for a,b,w,_,_ in EE]+[Point(NN[i]).buffer(R,quad_segs=10) for i,R,_,_ in pl])
land2=land.difference(river).union(isl)
beach=land.difference(land.buffer(-15)).difference(river.buffer(14))
blocks=land2.difference(road).difference(beach).buffer(-1.2).buffer(1.2).simplify(.5)
bl=[b for b in blocks.geoms if b.area>60]
rd=lambda cs:[round(v,1) for c in cs for v in c[:2]]
lots=[];B=[];rnd=random.Random(5)
hood=lambda lon,lat:P(lon,lat)
mont=Point(P(2.343,48.8868))
def district(c):
    lon=2.345+c.x/SC/73240;lat=48.858-c.y/SC/111200
    if (2.276<lon<2.292 and 48.843<lat<48.8515 and Point(c).distance(axis)<130) : return 't'   # Front de Seine
    if 2.354<lon<2.371 and 48.8205<lat<48.8295: return 't'            # Olympiades
    if lon>2.392 and (lat>48.872 or lat<48.85) and rnd.random()<.6: return 'c'
    if lat>48.889 and rnd.random()<.55: return 'c'
    if lat<48.8265 and rnd.random()<.55: return 'c'
    if 2.372<lon<2.385 and 48.827<lat<48.8345: return 'g'             # Bibliothèque
    if (lat>48.881 or lon>2.385 or lat<48.832) and rnd.random()<.4: return 'b'
    return 'h'
named=dict(zones);
for b in bl:
    typ='b';c=b.representative_point()
    z=[k for k,g in zones.items() if g.buffer(4).intersection(b).area>.3*b.area]
    if z: typ=z[0]
    elif b.distance(river)<3 and b.buffer(-5).area<.35*b.area: typ='quai'
    elif cite.contains(c) and b.area>0: typ='cite'
    elif b.distance(beach)<3: typ='cote'
    inter=[rd(h.coords[:-1]) for h in b.interiors]
    B.append([typ,rd(Polygon(b.exterior).exterior.coords[:-1])]+([inter] if inter else []))
    if typ not in('b','cite','cote'): continue
    if typ=='cite' and b.centroid.x>P(2.3475,48)[0]: B[-1][0]='parvis';continue
    Q=b.buffer(-(3.2 if b.area<2500 else 4),join_style=2,mitre_limit=2).simplify(1.2)
    for q in getattr(Q,'geoms',[Q]):
        if q.is_empty or q.area<110: continue
        dis=district(q.centroid); cs=list(orient(q.exterior).coords[:-1]) if False else list(q.exterior.coords[:-1])
        if not q.exterior.is_ccw: cs=cs[::-1]
        n=len(cs);dep=12.0
        while dep>4 and q.buffer(-dep).is_empty: dep-=1
        if q.buffer(-dep).is_empty: continue
        if dis=='t' and q.area>900:
            m=q.centroid; 
            if q.buffer(-13).contains(m):
                a=math.atan2(cs[1][1]-cs[0][1],cs[1][0]-cs[0][0]);h=[10,7.5]
                r=[(m.x+u*h[0]*math.cos(a)-v*h[1]*math.sin(a),m.y+u*h[0]*math.sin(a)+v*h[1]*math.cos(a)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
                lots.append(rd(r)+['g' if rnd.random()<.35 else 'c',rnd.randint(17,28)]);continue
        nrm=[]
        for i in range(n):
            a,e=cs[i],cs[(i+1)%n];l=math.dist(a,e);nrm.append((-(e[1]-a[1])/l,(e[0]-a[0])/l)) # intérieur (ccw)
        inn=[]
        for i in range(n):
            a,e=nrm[i-1],nrm[i];k=1+a[0]*e[0]+a[1]*e[1];k=max(k,.42);inn.append((cs[i][0]+(a[0]+e[0])/k*dep,cs[i][1]+(a[1]+e[1])/k*dep))
        hb=rnd.choice([5,6,6,6,7]) if dis=='h' else rnd.choice([3,4,5,6]) if dis=='b' else rnd.choice([6,8,10,12]) if dis!='g' else rnd.choice([9,12,15])
        if typ=='cote': hb=min(hb,5)
        for i in range(n):
            a,e,ia,ie=cs[i],cs[(i+1)%n],inn[i],inn[(i+1)%n];l=math.dist(a,e)
            if l<3: continue
            if (ie[0]-ia[0])*(e[0]-a[0])+(ie[1]-ia[1])*(e[1]-a[1])<=0.5: 
                if l<9: continue
                ie=ia=((ia[0]+ie[0])/2,(ia[1]+ie[1])/2)
            lw=16 if dis in'hb' else 30;k=max(1,round(l/lw))
            mx=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
            for j in range(k):
                if rnd.random()<(.10 if dis=='b' else .03) and k>2: continue
                hh=hb+rnd.choice([0,0,0,-1,1] if dis!='b' else [-1,0,1,2]);dd=dis if dis!='t' else 'c'
                if rnd.random()<.05 and dis in 'hb': dd='c'
                lots.append(rd([mx(a,e,j/k),mx(a,e,(j+1)/k),mx(ia,ie,(j+1)/k),mx(ia,ie,j/k)])+[dd,max(2,hh)])
real=sum(math.dist(NN[a],NN[b]) for a,b,_,_,r in EE if r);tot=sum(math.dist(NN[a],NN[b]) for a,b,*_ in EE)
landin=land.buffer(-14).difference(river).union(isl)
deck=road.intersection(river.buffer(1.5)).intersection(land.buffer(-3)).difference(isl.buffer(-1.5))
deck=unary_union([g for g in getattr(deck,'geoms',[deck]) if g.area>120])
par=[]
for g in getattr(deck,'geoms',[deck]):
    c=list(g.exterior.simplify(.6).coords)
    for a,b in zip(c,c[1:]):
        m=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
        if math.dist(a,b)>2 and m.distance(river.boundary)>1.7 and river.contains(m) and m.distance(isl)>2.5: par.append([round(v,1) for v in(*a,*b)])
def mp(g):return [rd(p.exterior.coords[:-1]) for p in getattr(g,'geoms',[g])]
out=dict(N=NN,E=EE,names=names,plaza=pl,river=mp(river.intersection(land.buffer(60)).simplify(.8)),isl=mp(isl),land=mp(land)[0],landin=mp(landin),deck=mp(deck.simplify(.5)),par=par,B=B,lots=lots,T={k:[round(x,1) for x in P(*v)] for k,v in T.items()},Z={k:rd(z.exterior.coords[:-1]) for k,z in zones.items()})
s=json.dumps(out,separators=(',',':'),ensure_ascii=False);open('data/city.json','w').write(s)
print(len(s),'nodes',len(NN),'edges',len(EE),'blocks',len(B),'lots',len(lots),'real %.0f%%'%(100*real/tot),'km',tot/1000,land.bounds)
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f,ax=plt.subplots(figsize=(17,14));ax.set_facecolor('#2a6f97')
def dr(g,c,z):
    for p in getattr(g,'geoms',[g]): ax.fill(*p.exterior.xy,c,zorder=z)
dr(land,'#e8d9a8',1);dr(river,'#2a6f97',2);dr(isl,'#ddd',3);[ax.plot([NN[a][0],NN[b][0]],[NN[a][1],NN[b][1]],c='#333' if r else '#999',lw=w/5,zorder=4.5) for a,b,w,_,r in EE]
for b in B: ax.fill(b[1][::2],b[1][1::2],'#cfc8b8' if b[0] in('b','cite','cote') else '#8fb56a' if b[0] not in('quai',) else '#b9a',zorder=5)
for l in lots: ax.fill(l[:8:2],l[1:8:2],{'h':'#f3e6c4','c':'#aaa','g':'#79a','b':'#b76'}[l[8]],zorder=6,lw=.2,ec='k')
ax.set_aspect('equal');ax.invert_yaxis();plt.tight_layout();plt.savefig('data/map.png',dpi=75)
