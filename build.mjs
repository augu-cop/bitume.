import {buildSync} from 'esbuild';import fs from 'fs';
buildSync({entryPoints:['src/game.js'],bundle:true,format:'iife',minify:true,outfile:'dist/bitume.js',loader:{'.json':'json'},target:'es2021',charset:'utf8'});
fs.writeFileSync('dist/index.html',fs.readFileSync('index.src.html','utf8').replace('<!--JS-->','<script src="bitume.js"></script>'));console.log(fs.statSync('dist/bitume.js').size)
