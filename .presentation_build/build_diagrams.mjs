import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { Presentation, PresentationFile } from 'file:///C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const workspaceDir = 'D:/AgriConnect_Real_Time';
const skillDir = 'C:/Users/ASUS/.codex/plugins/cache/openai-primary-runtime/presentations/26.915.20218/skills/presentations';
const runtimeModules = 'C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const tmpDir = path.join(workspaceDir, '.presentation_build');
const outputDir = path.join(workspaceDir, 'presentation_output');
const finalPath = path.join(outputDir, 'AgriConnect_Diagrams_For_PPT_v2.pptx');
await fs.mkdir(tmpDir, { recursive: true });
await fs.mkdir(outputDir, { recursive: true });
const { resolvePresentationFont, finalizePresentation } = await import(pathToFileURL(path.join(skillDir, 'container_tools/artifact_tool_utils.mjs')).href);
const font = resolvePresentationFont({ fontFamily: 'Arial' });
const ppt = Presentation.create({ slideSize: { width: 1280, height: 720 } });

const C = { bg:'#F7FAF6', ink:'#18352A', green:'#236B45', green2:'#3E8B5A', mint:'#DDEFE2', pale:'#EEF5EF', gold:'#D99C32', goldPale:'#F8EBCF', blue:'#39789B', bluePale:'#E3F0F5', white:'#FFFFFF', gray:'#607067', line:'#A6B8AA', red:'#B9604C', redPale:'#F6E8E4' };

function text(slide, value, x, y, w, h, size, color=C.ink, bold=false, align='left') {
  const s = slide.shapes.add({ geometry:'textbox', position:{left:x,top:y,width:w,height:h}, fill:'none', line:{fill:'none',width:0} });
  s.text = value;
  s.text.style = { typeface:font, fontSize:size, color, bold, alignment:align, verticalAlignment:'middle', wrap:'square', autoFit:'shrinkText', insets:{left:2,right:2,top:2,bottom:2} };
  return s;
}
function box(slide, label, x,y,w,h, fill=C.white, stroke=C.line, size=22, color=C.ink, bold=true, radius='rounded-xl') {
  const s = slide.shapes.add({ geometry:'roundRect', position:{left:x,top:y,width:w,height:h}, fill, line:{style:'solid',fill:stroke,width:1.5}, borderRadius:radius });
  s.text = label;
  s.text.style = { typeface:font, fontSize:size, color, bold, alignment:'center', verticalAlignment:'middle', wrap:'square', autoFit:'shrinkText', insets:{left:12,right:12,top:8,bottom:8} };
  return s;
}
function connect(slide,a,b,fromSide='right',toSide='left',color=C.green,width=2) {
  return slide.shapes.connect(a,b,{kind:'straight',fromSide,toSide,line:{style:'solid',fill:color,width},tail:{type:'triangle',width:'med',length:'med'}});
}
function associate(slide,a,b,fromSide='right',toSide='left',color=C.line,width=1.5) {
  return slide.shapes.connect(a,b,{kind:'straight',fromSide,toSide,line:{style:'solid',fill:color,width}});
}
function base(title, subtitle, n) {
  const s = ppt.slides.add(); s.background.fill=C.bg;
  text(s,title,62,34,1110,58,36,C.ink,true);
  text(s,subtitle,64,94,1100,34,17,C.gray,false);
  s.shapes.add({geometry:'line',position:{left:64,top:140,width:1152,height:0},fill:'none',line:{style:'solid',fill:'#D8E4D9',width:1.5}});
  text(s,`AGRICONNECT  •  REVIEW 2     |     ${String(n).padStart(2,'0')}`,64,677,1150,20,12,C.gray,true);
  return s;
}

// 1. Design Thinking
{
  const s=base('Design Thinking Process','How the project moves from user needs to an emulator-reviewed prototype',1);
  const items=[
    ['01','EMPATHIZE','Review farmer information needs',C.green],
    ['02','DEFINE','Information is spread across sources',C.blue],
    ['03','IDEATE','Unify key support features',C.gold],
    ['04','PROTOTYPE','Build the Flutter application',C.green2],
    ['05','TEST','Review screens on Android emulator',C.red],
  ];
  const x0=64, gap=18, w=216, y=280, h=190;
  items.forEach((it,i)=>{
    const x=x0+i*(w+gap);
    const circ=s.shapes.add({geometry:'ellipse',position:{left:x+76,top:y-76,width:64,height:64},fill:it[3],line:{fill:it[3],width:1}});
    circ.text=it[0]; circ.text.style={typeface:font,fontSize:23,bold:true,color:C.white,alignment:'center',verticalAlignment:'middle'};
    box(s,it[1]+'\n\n'+it[2],x,y,w,h,C.white,it[3],19,C.ink,true);
    if(i<items.length-1){
      const a=s.shapes.add({geometry:'line',position:{left:x+w,top:y+94,width:gap,height:0},fill:'none',line:{style:'solid',fill:C.line,width:2}});
      s.shapes.add({geometry:'triangle',position:{left:x+w+gap-8,top:y+87,width:14,height:14,rotation:90},fill:C.line,line:{fill:C.line,width:0}});
    }
  });
  text(s,'Reported project workbook: five user interviews informed the problem framing.',66,526,1120,42,17,C.gray,false,'center');
}

// 2. Architecture
{
  const s=base('AgriConnect Application Architecture','A high-level view of the mobile app and its configured services',2);
  const farmer=box(s,'FARMER\nSelects a feature',76,326,190,104,C.goldPale,C.gold,22);
  const app=box(s,'MOBILE APPLICATION\nFlutter • Dart • Riverpod',358,304,278,148,C.mint,C.green,24);
  const supa=box(s,'DATA & AUTHENTICATION\nSupabase\nConfigured application data',824,224,330,126,C.bluePale,C.blue,21);
  const ml=box(s,'PREDICTION SERVICE\nConfigured ML service\nUsed when available',824,422,330,126,C.goldPale,C.gold,21);
  connect(s,farmer,app,'right','left',C.green,2.5);
  associate(s,app,supa,'right','left',C.blue,2.5);
  associate(s,app,ml,'right','left',C.gold,2.5);
  text(s,'Feature request',267,294,95,24,14,C.gray,false,'center');
  text(s,'Data request / response',639,188,174,24,14,C.gray,false,'center');
  text(s,'Prediction request / response',640,516,178,36,14,C.gray,false,'center');
  text(s,'The diagram shows the configured service roles; it does not imply that every service is continuously available.',100,590,1080,36,15,C.gray,false,'center');
}

// 3. Proposed-system workflow
{
  const s=base('Proposed System Workflow','From a farmer’s feature selection to information displayed in AgriConnect',3);
  const farmer=box(s,'Farmer opens\nthe application',64,322,185,100,C.mint,C.green,21);
  const select=box(s,'Select a feature',300,322,185,100,C.white,C.green,21);
  const app=box(s,'AgriConnect\nprocesses request',536,322,210,100,C.bluePale,C.blue,21);
  const route=box(s,'Configured data\nor prediction service',798,322,220,100,C.goldPale,C.gold,20);
  const view=box(s,'Information appears\nin the selected screen',1070,322,170,100,C.mint,C.green,19);
  connect(s,farmer,select); connect(s,select,app); connect(s,app,route); connect(s,route,view);
  text(s,'Crop recommendations • Market information • Forecasts • Alerts • Chat',230,237,810,36,18,C.gray,false,'center');
  box(s,'Demonstration buyer listings use sample data; they are not verified active buyers.',230,500,810,76,C.redPale,'#D8A69A',18,C.red,false);
}

// 4. Use case diagram
{
  const s=base('Use Case Diagram','Primary interactions available through the farmer-facing application',4);
  const actor=box(s,'FARMER',88,329,166,78,C.goldPale,C.gold,22);
  const cases=[
    'Sign in','View dashboard','View crop recommendations',
    'View market information','View forecasts and alerts','Open chat'
  ];
  const spineX=340, firstY=170, rowGap=64;
  s.shapes.add({geometry:'line',position:{left:254,top:368,width:86,height:0},fill:'none',line:{style:'solid',fill:C.line,width:1.7}});
  s.shapes.add({geometry:'line',position:{left:spineX,top:firstY+25,width:0,height:rowGap*5},fill:'none',line:{style:'solid',fill:C.line,width:1.7}});
  cases.forEach((label,i)=>{
    const y=firstY+i*rowGap;
    const node=box(s,label,452,y,570,52,C.white,C.green,18,C.ink,false,'rounded-full');
    s.shapes.add({geometry:'line',position:{left:spineX,top:y+26,width:112,height:0},fill:'none',line:{style:'solid',fill:C.line,width:1.7}});
  });
  text(s,'The diagram represents application features; sample buyer listings do not imply a live buyer network.',270,555,890,32,15,C.gray,false,'center');
}

// 5. Activity diagram
{
  const s=base('Activity Diagram: Viewing Agricultural Information','A simplified activity flow for a feature request',5);
  const start=s.shapes.add({geometry:'ellipse',position:{left:92,top:312,width:52,height:52},fill:C.green,line:{fill:C.green,width:1}});
  const choose=box(s,'Choose a feature',215,290,190,96,C.white,C.green,21);
  const request=box(s,'Request available\ninformation',482,290,220,96,C.bluePale,C.blue,21);
  const decision=box(s,'Response\navailable?',785,290,170,96,C.goldPale,C.gold,19);
  const display=box(s,'Display information',1036,206,190,84,C.mint,C.green,19);
  const empty=box(s,'Show clear empty\nor unavailable state',1036,396,190,90,C.redPale,'#D8A69A',18,C.red,false);
  connect(s,start,choose); connect(s,choose,request); connect(s,request,decision);
  connect(s,decision,display,'right','left',C.green,2);
  connect(s,decision,empty,'right','left',C.red,2);
  text(s,'YES',973,222,50,22,13,C.green,true,'center');
  text(s,'NO',973,432,50,22,13,C.red,true,'center');
  text(s,'The application should not present missing price history as a zero price.',235,555,810,34,16,C.gray,false,'center');
}

const candidatePath=path.join(tmpDir,'candidate.pptx');
await (await PresentationFile.exportPptx(ppt)).save(candidatePath);
const result=await finalizePresentation({
  workspaceDir,candidatePath,finalPath,
  pythonExecutable:'C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
  integrityValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_layout_geometry.py'),
  layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],
  explicitTotalSlideCount:5,
  fontPolicy:{basis:'design',families:[font]},
  verifyArtifactToolImport:true,
  receiptPath:path.join(tmpDir,'validation-v2.json'),
});
console.log(JSON.stringify({finalPath,font,finalized:result},null,2));
