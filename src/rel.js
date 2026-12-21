// Relations avec les personnages de l'histoire : on gagne leur confiance en leur parlant et en réussissant les missions
import {G} from './util.js';
export const REL={
 Mado:{r:'garagiste',p:'Réparations gratuites au garage',l:['Tiens, le nouveau. Tu touches pas à mes clés.','Ah, te revoilà. Ta caisse fait encore un bruit bizarre ?','Viens, je t’offre un café. Le vrai, pas celui de la machine.','T’es comme mon fils, Nino. En moins doué avec une clé de 12.']},
 'Inès':{r:'pilote',p:'Un coup de fil par jour pour calmer la police',l:['On se connaît ? Non. Très bien.','Toi, tu conduis pas trop mal. Pour un piéton.','J’ai un cousin au commissariat. Si un jour t’es coincé, appelle.','Toi et moi, on est de la même trempe. Le ciel ou la route, peu importe.']},
 Rachid:{r:'chauffeur de taxi',p:'Taxi gratuit vers ton repère, une fois par jour',l:['Je prends pas de clients qui sentent l’embrouille.','Monte, je te dépose. Mais tu touches pas à la radio.','Si t’as besoin d’aller quelque part, tu m’appelles. Direct.','Paris, je la connais par cœur. Et toi, maintenant, t’es de la famille.']},
 Valmont:{r:'propriétaire de trop de choses',p:'Une enveloppe de 300 € par jour quand tu passes le voir',l:['Vous êtes… livreur ?','Nino. On dit que vous êtes efficace. J’aime l’efficacité.','Asseyez-vous. Un cognac ? Non ? Dommage.','Mon cher Nino, vous êtes le seul en qui j’ai confiance dans cette ville.']}};
export const NIV=[[0,'Inconnu'],[20,'Connaissance'],[45,'Pote'],[70,'Proche'],[90,'Famille']];
let getSV=()=>null,toast=()=>{};
const S=()=>{const s=getSV();if(!s)return null;s.rel=s.rel||{};s.relT=s.relT||{};for(const n in REL)s.rel[n]=s.rel[n]||0;return s};
export function relInit(g,t){getSV=g;toast=t}
const niv=v=>NIV.filter(([k])=>v>=k).pop();
export const rel=n=>{const s=S();return s?s.rel[n]||0:0};export const perk=n=>rel(n)>=45;
export function relGain(n,k){const SV=S();if(!SV||!REL[n])return;const a=rel(n),b=Math.min(100,a+k);SV.rel[n]=b;const A=niv(a),B=niv(b);if(B[0]>A[0])toast(`${n} : vous êtes maintenant « ${B[1]} »`+(b>=45&&a<45?` · ${REL[n].p}`:''));else if(k>=8)toast(`${n} t’apprécie un peu plus`)}
const once=(n,k)=>{const SV=S();if(!SV)return false;const d=G.days||0,id=n+k;if(SV.relT[id]===d)return false;SV.relT[id]=d;return true};
// parler à un personnage : une fois par jour, la confiance monte un peu ; renvoie sa réplique
export function relTalk(n,pay){if(!REL[n])return null;if(once(n,'t'))relGain(n,5);const v=rel(n),L=REL[n].l,i=Math.min(L.length-1,v<20?0:v<45?1:v<70?2:3);if(n=='Valmont'&&perk(n)&&once(n,'$')){pay&&pay(300);toast('Valmont te glisse une enveloppe : +300 €')}return L[i]}
export function relCall(n){if(!perk(n))return 'pas encore';if(!once(n,'call'))return 'demain';return 'ok'}
// panneau « Contacts » du menu Pause
export function relPanel(el,act){el.innerHTML='';for(const n in REL){const v=rel(n),[,t]=niv(v),d=document.createElement('div');d.className='relc';d.innerHTML=`<b>${n}</b> <i>${REL[n].r}</i><span class="relb"><span style="width:${v}%"></span></span><small>${t} · ${v}/100${v>=45?' · '+REL[n].p:' · à 45 : '+REL[n].p}</small>`;
 if((n=='Rachid'||n=='Inès')&&v>=45){const b=document.createElement('button');b.textContent=n=='Rachid'?'Appeler Rachid':'Appeler Inès';b.onclick=()=>act(n);d.appendChild(b)}el.appendChild(d)}}
