// aéroport : île ajoutée à l'est de la ville (données de rues, avant la construction du monde)
export const AIR={x0:1290,x1:1770,z0:-600,z1:800,rx:1660,rw:18,bz:107};
export function addAirport(D){const n=D.N.length,nm=D.names.length;D.names.push('Pont de l’Aéroport','Boulevard de l’Aérogare');
 D.N.push([1330,107],[1330,-60],[1440,-60],[1440,270],[1330,270]);
 for(const[a,b,w,k]of[[628,n,7,0],[n,n+1,6,1],[n+1,n+2,6,1],[n+2,n+3,6,1],[n+3,n+4,6,1],[n+4,n,6,1]])D.E.push([a,b,w,nm+k,1]);
 D.T.aeroport=[1440,107];D.T.aeropont=[1250,107];D.T.hangars=[1440,268]}
// [type, x0, x1, z0, z1] : 1 chaussée, 2 trottoir, 4 herbe, 5 pont
export const ZONES=[[1,1290,1770,-600,800],[4,1296,1600,-594,-100],[4,1296,1600,330,794],[4,1612,1634,-560,90],[4,1612,1634,124,760],[4,1686,1764,-590,790],
 [2,1296,1322,-54,98],[2,1296,1322,116,264],[2,1448,1512,-70,284],[1,1500,1612,-300,-100],[1,1500,1612,330,560],[5,1106,1292,99,115]];

// base militaire : île à l'ouest
export const BM={x0:-2080,x1:-1600,z0:-360,z1:660,rx:-1970};
export function addBase(D){const n=D.N.length,nm=D.names.length;D.names.push('Pont du Fort');D.N.push([-1590,375]);D.E.push([593,n,6,nm,1]);D.T.base=[-1590,375]}
ZONES.push([1,-2080,-1600,-360,660],[4,-2074,-1996,-352,652],[4,-1946,-1924,-340,-204],[4,-1946,-1924,-166,76],[4,-1946,-1924,114,326],[4,-1946,-1924,364,640],[4,-1776,-1606,-352,-256],[4,-1776,-1606,440,652],[2,-1712,-1612,-236,130],[5,-1602,-1470,368,382]);

// trois ports autour de la ville : commerce (nord), plaisance (sud), pêche et phare (est)
export function addPorts(D){const nm=D.names.length;D.names.push('Quai du Commerce','Quai de la Plaisance','Quai des Chalutiers');const add=(x,z)=>D.N.push([x,z])-1,e=(a,b,k,w=6)=>D.E.push([a,b,w,nm+k,1]);
 let a=add(235,-1112),b=add(235,-1196),c=add(120,-1196),d=add(350,-1196);e(642,a,0);e(a,b,0);e(b,c,0);e(b,d,0);
 a=add(-9,1052);b=add(215,1052);e(611,a,1,5);e(a,b,1,5);e(b,612,1,5);
 a=add(1142,484);b=add(1142,560);c=add(1142,440);e(624,a,2,5.5);e(a,b,2,5.5);e(a,c,2,5.5);
 D.T.portcommerce=[235,-1150];D.T.marina=[100,1052];D.T.portpeche=[1142,484]}
ZONES.push([1,60,440,-1290,-1060],[1,-30,250,1022,1078],[1,1086,1200,418,592],[2,1200,1252,500,509]);
