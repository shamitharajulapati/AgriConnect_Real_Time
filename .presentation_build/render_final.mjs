import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { FileBlob, PresentationFile } from 'file:///C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const skill='C:/Users/ASUS/.codex/plugins/cache/openai-primary-runtime/presentations/26.915.20218/skills/presentations';
const { RUNTIME_NODE_MODULES='C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules' }=process.env;
const presentation=await PresentationFile.importPptx(await FileBlob.load('D:/AgriConnect_Real_Time/presentation_output/AgriConnect_Diagrams_For_PPT_v2.pptx'));
const dir='D:/AgriConnect_Real_Time/.presentation_build/previews'; await fs.mkdir(dir,{recursive:true});
for(let i=0;i<presentation.slides.items.length;i++){
  const slide=presentation.slides.items[i];
  const blob=await presentation.export({slide,format:'png',scale:1});
  await fs.writeFile(path.join(dir,`slide-${i+1}.png`),new Uint8Array(await blob.arrayBuffer()));
}
console.log(dir);
