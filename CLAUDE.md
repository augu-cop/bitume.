# BITUME — consignes pour Claude

Jeu en monde ouvert dans un Paris fictif (alternative à GTA, sans online), en three.js. Deux personnes le font évoluer chacune avec son Claude : Augustin (propriétaire, compte GitHub `augu-cop`) et son cousin. Parle-leur en français, ton familier.

## Règle d'or : on travaille à deux sur la même branche
1. **Avant de toucher quoi que ce soit** : `git pull --rebase origin main` (l'autre a peut-être poussé entre-temps).
2. Fais des changements ciblés, puis `node build.mjs` pour vérifier que ça compile.
3. Teste (voir plus bas), puis commit avec un message clair en français.
4. `git pull --rebase origin main` encore une fois, règle les conflits s'il y en a, puis `git push origin main`.
5. Chaque push sur `main` remet le jeu en ligne tout seul (GitHub Actions → GitHub Pages, environ 2 min). Ne pousse jamais quelque chose qui ne compile pas : ça casserait le jeu pour les deux.

Ne réécris pas un fichier entier pour un petit changement : l'autre travaille peut-être dans le même fichier. Ne force jamais un push (`--force`).

## Structure
- `src/` : tout le code du jeu (modules ES, assemblés par esbuild en `dist/bitume.js`).
  - `game.js` : boucle principale, joueur, caméra, menus, sauvegarde (`localStorage`, clé `bitume1`), rendu et post-traitement.
  - `world.js` : génération de la ville (rues, immeubles, arbres, lampadaires). `photo.js` : matières photo des façades et fenêtres. `close.js` : détails proches (vitrines, reflets).
  - `env.js` : ciel, nuages, soleil, eau, météo. `cine.js` : reflets écran, rayons de soleil, flou de mouvement, halo. `ssao.js` : occlusion ambiante. `glow.js` : halos des réverbères.
  - `inside.js` : intérieurs (bar, boutique, appart, casino, armurerie…). `people.js`, `bodies.js` : passants. `dogs.js` : chiens en laisse. `terrasses.js` : clients assis aux terrasses. `rel.js` : relations avec Mado, Inès, Rachid et Valmont (panneau Contacts du menu Pause). `snow.js` : flocons (neige au sol dans `cine.js`).
  - `cars.js`, `realcars.js`, `carmodels.js` : véhicules. `craft.js`, `airport.js`, `ports.js`, `base.js` : avions, aéroport, ports, base militaire.
  - `missions.js`, `acte2.js`, `goals.js` : histoire et missions. `monuments.js`, `eiffel.js`, `repere.js`, `statues.js`, `quartiers.js` : monuments et quartiers.
- `index.src.html` : page, HUD, menus (Échap = pause). `build.mjs` en tire `dist/index.html`.
- `dist/` : fichiers statiques (modèles, textures, voitures garées, statues). `dist/bitume.js` et `dist/index.html` sont générés : ne pas les committer.
- `conv/` : scripts de préparation hors ligne (`autos.py` + `autos_reel.py` : carrosseries, `parc.js` : voitures garées) (Blender `bpy`, meshoptimizer). Ils lisent des sources qui ne sont pas dans le dépôt ; leurs résultats sont déjà dans `dist/`.
- `tests/` : tests navigateur (Playwright + swiftshader).

## Construire et tester
```
npm ci
node build.mjs                 # doit afficher la taille de dist/bitume.js
node tests/u1.mjs              # 150 portes de bâtiments s'ouvrent ({"ok":150})
node tests/t5.mjs              # missions + perf (triangles)
node tests/f2.mjs              # test au hasard : doit finir par "erreurs 0"
node tests/q2.mjs              # bouton Débloquer
node tests/gx.mjs nom          # captures dans shots/ (rue, coucher de soleil, Seine, nuit)
node tests/v5.mjs "v4,v26"     # planche de véhicules (shots/z.jpg)
node tests/neige.mjs, seine.mjs, degats.mjs, rel.mjs   # neige, Seine, dégâts, contacts
```
Lance-les depuis la racine du dépôt, un seul à la fois (ils utilisent le port 8123). Si Playwright ne trouve pas de navigateur : `npx playwright install chromium`. `window.BITUME` expose l'état du jeu pour les tests (`G`, `step`, `render`, `tp`, `inside`, `quality`…).

## Conventions
- Tout le texte du jeu est en français. Noms, marques, voitures et personnages sont inventés : pas de vraies marques.
- Le jeu doit rester fluide : chaque effet lourd est lié au niveau de qualité `G.q` (0 à 3). Vérifie le nombre de triangles avec `t5`.
- Chaque sous-système de la boucle est isolé (try/catch + `oops`) : une erreur ne doit jamais figer le jeu.
- Modèles et textures externes : uniquement CC0 ou CC-BY 4.0, avec une ligne dans les crédits (menu Pause).
- La sauvegarde ne doit jamais casser : si tu ajoutes un champ à `SV`, donne-lui une valeur par défaut au chargement.
