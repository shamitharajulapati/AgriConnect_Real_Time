import fs from 'node:fs/promises';
import path from 'node:path';
import { FileBlob, PresentationFile } from 'file:///C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=await PresentationFile.importPptx(await FileBlob.load('E:/AgriCOnnect pdfs/EPICS Template-1.pptx'));
const dir='D:/AgriConnect_Real_Time/.presentation_build/template_previews'; await fs.mkdir(dir,{recursive:true});
console.log('slides',p.slides.items.length,'size',p.slideSize);
for(let i=0;i<p.slides.items.length;i++){
 const slide=p.slides.items[i];
 const image=await p.export({slide,format:'png',scale:0.5});
 await fs.writeFile(path.join(dir,`slide-${i+1}.png`),new Uint8Array(await image.arrayBuffer()));
}
console.log(dir);
