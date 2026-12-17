import fs from 'node:fs/promises';
import path from 'node:path';
import { FileBlob, PresentationFile } from 'file:///C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const pres=await PresentationFile.importPptx(await FileBlob.load('D:/AgriConnect_Real_Time/presentation_output/AgriConnect_EPICS_Review2_Attractive.pptx'));
const dir='D:/AgriConnect_Real_Time/.presentation_build/full_deck_previews'; await fs.mkdir(dir,{recursive:true});
for(let i=0;i<pres.slides.items.length;i++){
 const slide=pres.slides.items[i]; const b=await pres.export({slide,format:'png',scale:0.75});
 await fs.writeFile(path.join(dir,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await b.arrayBuffer()));
}
console.log(`Rendered ${pres.slides.items.length} slides to ${dir}`);
