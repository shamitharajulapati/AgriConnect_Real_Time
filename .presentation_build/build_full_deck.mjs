import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { Presentation, PresentationFile } from 'file:///C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const workspace='D:/AgriConnect_Real_Time';
const build=path.join(workspace,'.presentation_build');
const outDir=path.join(workspace,'presentation_output');
const finalPath=path.join(outDir,'AgriConnect_EPICS_Review2_Attractive.pptx');
const skill='C:/Users/ASUS/.codex/plugins/cache/openai-primary-runtime/presentations/26.915.20218/skills/presentations';
await fs.mkdir(build,{recursive:true}); await fs.mkdir(outDir,{recursive:true});
const {resolvePresentationFont,finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const font=resolvePresentationFont({fontFamily:'Arial'});
const p=Presentation.create({slideSize:{width:1280,height:720}});
const K={navy:'#15364A',deep:'#122D3D',green:'#25744F',green2:'#3D9164',mint:'#DCEFE4',bg:'#F7FAF8',white:'#FFFFFF',ink:'#18323F',muted:'#60717A',line:'#DAE5DF',gold:'#D9A13B',goldPale:'#FBF1DA',blue:'#397DA0',bluePale:'#E4F1F6',red:'#B95D4B',redPale:'#F8E9E5',grayPale:'#EEF2F2'};

function addText(s,value,x,y,w,h,size=21,color=K.ink,bold=false,align='left',opts={}){
 const sh=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}}); sh.text=value;
 sh.text.style={typeface:font,fontSize:size,color,bold,alignment:align,verticalAlignment:opts.vAlign||'middle',wrap:'square',autoFit:opts.autoFit||'shrinkText',lineSpacing:opts.lineSpacing||1.03,insets:{left:opts.pad??2,right:opts.pad??2,top:opts.padTop??2,bottom:opts.padBottom??2}}; return sh;
}
function rect(s,x,y,w,h,fill,stroke='none',radius=0){return s.shapes.add({geometry:radius?'roundRect':'rect',position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:stroke,width:stroke==='none'?0:1.2},...(radius?{borderRadius:radius}:{})});}
function line(s,x1,y1,x2,y2,color=K.line,width=1.5){return s.shapes.add({geometry:'line',position:{left:x1,top:y1,width:x2-x1,height:y2-y1},fill:'none',line:{style:'solid',fill:color,width}});}
function box(s,label,x,y,w,h,fill=K.white,stroke=K.line,size=21,color=K.ink,bold=true,round=14){
 const sh=rect(s,x,y,w,h,fill,stroke,round); sh.text=label; sh.text.style={typeface:font,fontSize:size,color,bold,alignment:'center',verticalAlignment:'middle',wrap:'square',autoFit:'shrinkText',lineSpacing:1.02,insets:{left:12,right:12,top:8,bottom:8}}; return sh;
}
function connect(s,a,b,{from='right',to='left',color=K.green,width=2,arrow=true,kind='straight'}={}){
 return s.shapes.connect(a,b,{kind,fromSide:from,toSide:to,line:{style:'solid',fill:color,width},...(arrow?{tail:{type:'triangle',width:'med',length:'med'}}:{})});
}
function slideBase(section,title,page,sub=''){
 const s=p.slides.add(); s.background.fill=K.bg;
 rect(s,0,0,13,720,K.green);
 addText(s,section.toUpperCase(),68,24,1000,22,13,K.green,true);
 addText(s,title,68,50,1144,54,34,K.deep,true);
 if(sub) addText(s,sub,70,106,1130,32,17,K.muted,false);
 line(s,68,145,1212,145,K.line,1.2);
 line(s,68,671,1212,671,K.line,1);
 addText(s,'AGRICONNECT  |  EPICS REVIEW 2',68,678,680,18,11,K.muted,true);
 addText(s,String(page).padStart(2,'0'),1160,676,52,20,12,K.muted,true,'right');
 return s;
}
function heading(s,label,x,y,w,color=K.green){addText(s,label.toUpperCase(),x,y,w,23,14,color,true);}
function body(s,txt,x,y,w,h,size=20,color=K.ink){addText(s,txt,x,y,w,h,size,color,false,'left',{vAlign:'top',pad:0,lineSpacing:1.05});}
function bulletLines(items){return items.map(x=>'•  '+x).join('\n');}
function note(s,source){try{s.speakerNotes.textFrame.setText(source);}catch{}}
function smallRule(s,x,y,w,color=K.green){rect(s,x,y,w,4,color);}

// 1 — Cover
{
 const s=p.slides.add(); s.background.fill=K.deep;
 const cover=await fs.readFile(path.join(build,'cover_agriculture.png'));
 s.images.add({blob:new Uint8Array(cover),contentType:'image/png',alt:'Indian farmer looking across a crop field at sunrise while using a smartphone',fit:'cover',position:{left:626,top:0,width:654,height:720}});
 rect(s,0,0,626,720,K.deep);
 addText(s,'SIDDHARTHA ACADEMY OF HIGHER EDUCATION',58,38,520,24,14,'#C7D9D0',true);
 addText(s,'DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING',58,67,520,24,13,'#AFC4BA',true);
 smallRule(s,60,145,76,K.gold);
 addText(s,'AGRICONNECT',58,180,540,66,46,K.white,true);
 addText(s,'A Mobile Platform for Agricultural\nMarket Intelligence and Decision Support',60,253,530,110,30,K.white,true,'left',{vAlign:'top'});
 addText(s,'EPICS  •  REVIEW 2',61,400,450,30,18,'#DCEFE4',true);
 addText(s,'Presented by\nShamitha Rajulapati\nB.Tech, Computer Science and Engineering',61,463,500,110,19,K.white,false,'left',{vAlign:'top'});
 addText(s,'October 2026',61,633,420,22,15,'#C7D9D0',false);
 note(s,'Cover photograph generated for this presentation. Project identity and presenter name are based on the supplied AgriConnect report.');
}

// 2 — Outline
{
 const s=slideBase('Review overview','Presentation Outline',2,'A project review from problem framing through implementation evidence');
 const left=['01  Abstract','02  Introduction','03  Motivation','04  Problem Statement','05  Objectives','06  Literature Review','07  Design Thinking'];
 const right=['08  Software Requirement Analysis','09  Software Design','10  Proposed System','11  Results and Discussion','12  Conclusion and Future Work','13  Client Satisfaction Report','14  References'];
 left.forEach((t,i)=>{addText(s,t,92,178+i*61,490,42,21,i===5?K.green:K.ink,i===5);line(s,92,224+i*61,560,224+i*61,K.line,1);});
 right.forEach((t,i)=>{addText(s,t,654,178+i*61,530,42,21,K.ink,false);line(s,654,224+i*61,1185,224+i*61,K.line,1);});
}

// 3 — Abstract
{
 const s=slideBase('Project summary','Abstract',3,'');
 const abstract='Agriculture depends on timely information about crops, markets and prices, yet farmers may need to consult separate sources to compare these factors. AgriConnect is a mobile application prototype that brings selected agricultural decision-support features into one interface. The project addresses this information-access gap through screens for crop recommendations, market information, price forecasts, alerts and communication. The application is developed with Flutter and Dart, uses Riverpod for state management, and connects to configured data services including Supabase. Prediction-related features can use a configured machine-learning service. The prototype was built and installed on an Android emulator, and its main screens were reviewed; a Flutter smoke test passed. Buyer listings shown for demonstration are sample data, not verified or active buyers. These results demonstrate the app interface and build workflow, but do not establish forecast accuracy, real transactions or increased farmer income. AgriConnect provides a foundation for further evaluation using verified agricultural data, broader device testing and feedback from intended users.';
 body(s,abstract,86,178,1090,365,23,K.ink);
 heading(s,'Keywords',86,565,120);
 addText(s,'Agricultural decision support  •  Flutter  •  Market information  •  Crop recommendation  •  Price forecasting',86,589,1080,42,18,K.green,true);
 note(s,'Project implementation and testing claims are limited to the current prototype walkthrough and recorded smoke test.');
}

// 4 — Introduction background
{
 const s=slideBase('Introduction','Agricultural Decisions Depend on Connected Information',4,'Farm decisions combine local conditions with changing market information');
 heading(s,'Decision context',86,190,460);
 body(s,'Farmers choose what to grow and when to sell while considering soil and seasonal conditions, market demand and prices. Reviewing these factors together can require information from multiple sources.',86,224,490,170,23);
 heading(s,'Information gap',664,190,460,K.blue);
 body(s,'When relevant information is fragmented or difficult to access, comparing options becomes harder. A mobile interface can organize selected information and decision-support features in one place.',664,224,500,170,23);
 rect(s,86,444,1078,105,K.mint,'none',12);
 addText(s,'Project focus',108,460,200,24,14,K.green,true);
 addText(s,'Build a farmer-facing mobile prototype that brings selected agricultural information and support features together.',108,488,1010,42,23,K.deep,true);
}

// 5 — Project overview and tech
{
 const s=slideBase('Introduction','AgriConnect at a Glance',5,'A mobile prototype for accessing agricultural decision-support features');
 const entries=[
  ['MOBILE APP','Flutter • Dart','Farmer-facing interface'],
  ['STATE MANAGEMENT','Riverpod','Screen and application state'],
  ['DATA SERVICES','Supabase','Configured data and authentication'],
  ['PREDICTION SERVICE','Python / Flask ML service','Used through configured endpoint when available'],
  ['SUPPORTING CODE','Node.js / Express','Backend service exists in the project; current app request path is configuration-dependent']
 ];
 entries.forEach((a,i)=>{
  const y=176+i*86; addText(s,a[0],92,y,220,22,13,K.green,true); addText(s,a[1],320,y-4,350,32,22,K.deep,true); addText(s,a[2],680,y-3,480,35,17,K.muted,false); line(s,92,y+58,1170,y+58,K.line,1);
 });
 addText(s,'Main screens',92,616,140,24,14,K.green,true);
 addText(s,'Sign-in  •  Dashboard  •  Crop recommendations  •  Market  •  Forecasts  •  Alerts  •  Chat',240,610,920,34,17,K.ink,false);
}

// 6 — Motivation
{
 const s=slideBase('Motivation','Why Build a Unified Agricultural App?',6,'The project is motivated by the effort involved in finding and comparing useful information');
 const topics=[
  ['CURRENT EXPERIENCE','Farmers may use different sources for crop, market and price information.'],
  ['PRACTICAL NEED','A single mobile interface can make selected information easier to review together.'],
  ['PROJECT RESPONSE','AgriConnect groups recommendation, market, forecast, alert and communication screens.'],
  ['INTENDED VALUE','The prototype demonstrates a foundation for more informed planning; user and farm outcomes still require evaluation.']
 ];
 topics.forEach((a,i)=>{let y=178+i*112; addText(s,String(i+1).padStart(2,'0'),92,y,60,45,26,i===3?K.gold:K.green,true); heading(s,a[0],166,y,240); body(s,a[1],166,y+31,940,58,20); if(i<3)line(s,166,y+97,1158,y+97,K.line,1);});
}

// 7 — Problem statement
{
 const s=slideBase('Problem Statement','Information Is Difficult to Review in One Place',7,'The prototype focuses on access and presentation, not proof of improved farm outcomes');
 const rows=[['CURRENT STATE','Crop, market and price-related information can be distributed across separate sources.'],['PROBLEM','Farmers may find it difficult to compare relevant details while planning.'],['IMPACT','Information gaps can limit the usefulness of a decision, especially when data is late or incomplete.'],['PROJECT GAP','A unified mobile experience with clearly presented information and decision-support screens.'],['SCOPE','AgriConnect demonstrates this interface; recommendation and forecast quality must be tested independently.']];
 rows.forEach((r,i)=>{const y=175+i*89; heading(s,r[0],92,y,220,i===4?K.gold:K.green); body(s,r[1],332,y-2,820,56,20); if(i<4)line(s,92,y+67,1170,y+67,K.line,1);});
}

// 8 — Objectives
{
 const s=slideBase('Project Objectives','Three Objectives Guide the Review',8,'');
 const objs=[
  ['01','DEVELOP','Create a mobile application that brings crop, market, forecast, alert and communication screens together.'],
  ['02','INTEGRATE','Connect the app to configured data services and prediction functionality.'],
  ['03','EVALUATE','Demonstrate the prototype on an Android emulator using clearly identified sample data.']
 ];
 objs.forEach((o,i)=>{const x=88+i*378; rect(s,x,214,332,300,i===1?K.deep:K.white,i===1?K.deep:K.line,16); addText(s,o[0],x+26,238,70,50,30,i===1?K.gold:K.green,true); addText(s,o[1],x+26,309,275,35,17,i===1?K.white:K.green,true); body(s,o[2],x+26,361,278,125,20,i===1?K.white:K.ink);});
}

// 9-14 — Literature review, two works each
const lit=[
 {title:'AI and Crop Recommendation',items:[
  {authors:'Ali et al. (2025)',title:'Artificial Intelligence for Sustainable Agriculture: A Comprehensive Review of AI-Driven Technologies in Crop Production',method:'Systematic review of AI, machine-learning and time-series applications across crop production.',finding:'Identifies crop selection, yield estimation and resource management as active applications; data quality and deployment remain challenges.',doi:'10.3390/su17052281'},
  {authors:'Kiran et al. (2024)',title:'A Machine Learning-Enabled System for Crop Recommendation',method:'Compares Gaussian Naive Bayes, SVM, logistic regression, decision tree and random forest using crop and environmental inputs.',finding:'Reports high classifier scores on its own dataset; the results do not establish AgriConnect performance.',doi:'10.3390/engproc2024067051'}]},
 {title:'IoT and Data-Driven Crop Decisions',items:[
  {authors:'Bouni et al. (2024)',title:'Integrated IoT Approaches for Crop Recommendation and Yield-Prediction Using Machine-Learning',method:'Combines IoT-derived environmental data with machine-learning classifiers for recommendation and yield prediction.',finding:'Shows how sensor inputs can support agricultural decisions; AgriConnect does not claim live soil-sensor integration.',doi:'10.3390/iot5040028'},
  {authors:'Senapaty et al. (2023)',title:'IoT-Enabled Soil Nutrient Analysis and Crop Recommendation Model for Precision Agriculture',method:'Collects soil and environmental readings through sensors, stores data in the cloud and applies an optimized MSVM-DAG classifier.',finding:'Reports 97.3% accuracy for its proposed model against selected classifier baselines on the study dataset.',doi:'10.3390/computers12030061'}]},
 {title:'Agricultural Price Forecasting',items:[
  {authors:'Sun et al. (2023)',title:'Agricultural Product Price Forecasting Methods: A Review',method:'Reviews statistical, intelligent and combined forecasting approaches for agricultural prices.',finding:'Highlights combined models and multi-source inputs as research directions; both predicted values and trends need evaluation.',doi:'10.3390/agriculture13091671'},
  {authors:'Theofilou et al. (2025)',title:'Predicting Prices of Staple Crops Using Machine Learning: A Systematic Review of Studies on Wheat, Corn, and Rice',method:'Systematic review of published ML, deep-learning, ensemble and time-series studies for staple crop prices.',finding:'Discusses generalization, interpretability and model complexity as continuing challenges.',doi:'10.3390/su17125456'}]},
 {title:'Forecasting Algorithms and Error Correction',items:[
  {authors:'Zhang et al. (2025)',title:'Price Prediction for Fresh Agricultural Products Based on a Boosting Ensemble Algorithm',method:'Evaluates LightGBM for banana, beef and crucian-carp prices against ARIMA and machine-learning baselines.',finding:'Reports lower errors and stable performance for its selected datasets and time windows.',doi:'10.3390/math13010071'},
  {authors:'Li and Lian (2025)',title:'A Forecasting Approach for Wholesale Market Agricultural Product Prices Based on Combined Residual Correction',method:'Combines SSA-optimized SVR and ELM residual correction using an IOWA weighting method.',finding:'Outperforms nine individual baselines on monthly Beijing pork-price data; findings are dataset-specific.',doi:'10.3390/app15105575'}]},
 {title:'Hybrid Forecasting and Regional Crop Patterns',items:[
  {authors:'Wang et al. (2026)',title:'A Hybrid Secondary-Decomposition and Intelligent-Optimization Framework for Agricultural Product Price Forecasting',method:'Combines CEEMDAN and VMD decomposition with GRU and an improved evolutionary optimizer.',finding:'Evaluates wheat, Chinese cabbage and broiler-chicken prices; reports improved fit, with greater model complexity.',doi:'10.3390/su18042057'},
  {authors:'Lahza et al. (2023)',title:'Optimization of Crop Recommendations Using Novel Machine Learning Techniques',method:'Analyzes regional crop-area and yield data using clustering and partitioning approaches.',finding:'Uses regional crop patterns to support recommendations and highlights the importance of local data.',doi:'10.3390/su15118836'}]},
 {title:'Yield Recommendation and Decision Support',items:[
  {authors:'Vidhya et al. (2023)',title:'Agricultural Farm Production Model for Smart Crop Yield Recommendations Using Machine Learning Techniques',method:'Compares machine-learning approaches for crop-yield recommendations from weather and soil conditions.',finding:'Reports KNN as the best-performing method within its specific comparison.',doi:'10.3390/engproc2023059020'},
  {authors:'Senapaty et al. (2024)',title:'A Decision Support System for Crop Recommendation Using Machine Learning Classification Algorithms',method:'Combines regional crop records, SMOTE balancing and a comparison of 13 classification algorithms.',finding:'Reports SGDC as the top classifier after balancing on its dataset; this result requires local validation before reuse.',doi:'10.3390/agriculture14081256'}]}
];
for(let i=0;i<lit.length;i++){
 const s=slideBase('Literature Review',lit[i].title,9+i,'Two studies relevant to agricultural decision support');
 lit[i].items.forEach((it,j)=>{
  const y=174+j*232;
  rect(s,86,y,5,194,j===0?K.green:K.gold);
  addText(s,it.authors.toUpperCase(),111,y+2,1060,23,13,j===0?K.green:K.gold,true);
  addText(s,it.title,111,y+29,1056,48,21,K.deep,true,'left',{vAlign:'top'});
  body(s,`Method: ${it.method}\nFinding: ${it.finding}`,111,y+84,1055,96,17.5,K.ink);
  addText(s,`DOI: ${it.doi}`,111,y+182,1000,20,12,K.muted,false);
 });
 note(s,`Sources: https://doi.org/${lit[i].items[0].doi} ; https://doi.org/${lit[i].items[1].doi}`);
}

// 15 — DT empathize/define
{
 const s=slideBase('Design Thinking','Empathize and Define',15,'Use documented user needs to keep the project problem clear');
 heading(s,'Empathize',92,188,450);
 body(s,'The completed project workbook records five user interviews. These notes informed the focus on farmer access to crop, market and price-related information.',92,226,480,145,23);
 rect(s,92,398,480,116,K.mint,'none',12); addText(s,'DESIGN INPUT',114,414,210,22,13,K.green,true); body(s,'Information should be easy to find and review from a mobile device.',114,446,420,52,19);
 heading(s,'Define',668,188,450,K.blue);
 body(s,'Farmers may need to move between separate sources to review information relevant to a crop or selling decision.',668,226,470,145,23);
 rect(s,668,398,480,116,K.bluePale,'none',12); addText(s,'PROBLEM FOCUS',690,414,210,22,13,K.blue,true); body(s,'How might a mobile app bring selected agricultural information together without overstating its reliability?',690,446,420,58,18);
 note(s,'The workbook records five interviews; this presentation does not independently validate the interview process or sample.');
}
// 16 — Ideate
{
 const s=slideBase('Design Thinking','Ideate: Organize the Support Features',16,'Translate the information need into a focused mobile experience');
 const needs=[['CROP CHOICE','Recommendation screens'],['MARKET REVIEW','Market information'],['PRICE PLANNING','Forecast and alert views'],['COMMUNICATION','Chat-related screens']];
 needs.forEach((a,i)=>{const y=184+i*103; addText(s,String(i+1).padStart(2,'0'),98,y,60,45,25,K.green,true); heading(s,a[0],176,y,255); addText(s,a[1],480,y-1,520,40,22,K.ink,false); line(s,176,y+61,1140,y+61,K.line,1);});
 addText(s,'Design principle',98,610,175,22,13,K.gold,true); addText(s,'Show what is available, make missing data visible, and label demonstration content.',270,603,880,35,19,K.deep,true);
}
// 17 — Prototype
{
 const s=slideBase('Design Thinking','Prototype: AgriConnect Mobile Interface',17,'The prototype presents the main farmer journeys in one application');
 const features=['Sign-in and dashboard','Crop recommendation screens','Market information','Price forecast and alerts','Chat-related screens','Sample buyer listings'];
 features.forEach((a,i)=>{const col=i%2,row=Math.floor(i/2),x=100+col*545,y=188+row*124; rect(s,x,y,490,88,K.white,K.line,12); addText(s,String(i+1).padStart(2,'0'),x+18,y+17,52,48,24,K.green,true); addText(s,a,x+83,y+15,380,55,20,K.deep,true);});
 rect(s,100,584,1035,46,K.goldPale,'none',10); addText(s,'Buyer cards in the demo use mock sample listings; they are not verified buyers.',119,592,995,30,16,K.deep,true);
}
// 18 — Test
{
 const s=slideBase('Design Thinking','Test: Review and Improve',18,'Prototype checks focus on launch, navigation, data presentation and clarity');
 const steps=[['BUILD','Debug APK generated'],['INSTALL','Installed on Android emulator'],['WALKTHROUGH','Main screens reviewed'],['CHECK','Smoke test passed']];
 steps.forEach((a,i)=>{const x=94+i*286; const node=box(s,a[0],x,238,222,52,i===3?K.mint:K.white,i===3?K.green:K.line,16,i===3?K.green:K.deep,true); body(s,a[1],x,309,222,68,17,K.ink); if(i<3){line(s,x+222,264,x+270,264,K.green,2); s.shapes.add({geometry:'triangle',position:{left:x+260,top:257,width:14,height:14,rotation:90},fill:K.green,line:{fill:K.green,width:0}});}});
 rect(s,94,444,1085,102,K.bluePale,'none',12); addText(s,'TEST BOUNDARY',116,460,200,22,13,K.blue,true); body(s,'A passing smoke test and emulator walkthrough confirm basic demonstrability. They do not verify model accuracy, all user flows, or performance across devices.',116,492,1020,42,19);
}

// 19 — Functional requirements
{
 const s=slideBase('Software Requirement Analysis','Functional Requirements',19,'What the prototype is expected to let a farmer do');
 const req=['Access the farmer sign-in flow.','Open the dashboard and navigate to available features.','View crop recommendation information.','Review available market and price information.','Open forecast and alert views.','Access chat-related screens.','Identify buyer listings used as sample demonstration data.'];
 req.forEach((r,i)=>{const y=174+i*64; addText(s,String(i+1).padStart(2,'0'),96,y,55,38,20,K.green,true); addText(s,r,165,y,980,42,20,K.ink,false); line(s,165,y+48,1150,y+48,K.line,1);});
}
// 20 — Tech requirements
{
 const s=slideBase('Software Requirement Analysis','Technology and Integration Requirements',20,'The application uses configured services; endpoint availability affects feature behavior');
 const cols=[['MOBILE CLIENT','Flutter and Dart\nRiverpod state management'],['DATA AND AUTH','Supabase services\nConfigured project access'],['PREDICTION','Python ML service\nConfigured endpoint'],['SUPPORTING API','Node.js / Express code\nIncluded in repository; active request path depends on configuration']];
 cols.forEach((c,i)=>{const x=82+i*288; heading(s,c[0],x,198,255,i===2?K.gold:K.green); line(s,x,231,x+238,231,i===2?K.gold:K.green,3); body(s,c[1],x,252,245,126,20);});
 rect(s,82,448,1096,112,K.grayPale,'none',12); heading(s,'Integration note',106,464,250,K.blue); body(s,'The mobile app uses configured Supabase access and a configured prediction-service URL. Availability and actual response behavior should be verified in the target environment.',106,493,1035,48,18);
}
// 21 — Quality constraints
{
 const s=slideBase('Software Requirement Analysis','Quality Requirements and Scope Boundaries',21,'Reliability includes honest handling of unavailable or sample information');
 const left=[['USABILITY','Clear navigation and readable mobile screens.'],['DATA PRESENTATION','Missing history should appear as unavailable, not as a zero value.'],['DISCLOSURE','Sample listings must be distinguished from verified market participants.']];
 const right=[['TESTABILITY','Features should be checked against expected behavior and real data.'],['PORTABILITY','Test on additional Android devices and network conditions.'],['LIMITATION','Forecast and crop recommendation accuracy are not yet established.']];
 for(let i=0;i<3;i++){const y=183+i*140; heading(s,left[i][0],92,y,430); body(s,left[i][1],92,y+31,450,72,18); heading(s,right[i][0],674,y,440,K.blue); body(s,right[i][1],674,y+31,455,72,18); if(i<2)line(s,92,y+112,1150,y+112,K.line,1);}
}

// 22 — SDLC
{
 const s=slideBase('Software Design','Software Development Life Cycle',22,'An iterative process used to build and review the AgriConnect prototype');
 const phases=[['REQUIREMENTS','Identify farmer needs and feature scope'],['DESIGN','Plan screens, data flow and service roles'],['IMPLEMENT','Build Flutter UI and service integration'],['TEST','Run checks and emulator walkthrough'],['REFINE','Address defects and improve data states']];
 phases.forEach((a,i)=>{const x=77+i*239; box(s,a[0],x,224,203,58,i===4?K.goldPale:K.white,i===4?K.gold:K.green,15,i===4?K.deep:K.green,true); body(s,a[1],x+2,303,198,94,18); if(i<4){line(s,x+203,253,x+232,253,K.green,2);s.shapes.add({geometry:'triangle',position:{left:x+222,top:246,width:14,height:14,rotation:90},fill:K.green,line:{fill:K.green,width:0}});}});
 rect(s,100,450,1050,94,K.mint,'none',12); addText(s,'REVIEW CYCLE',123,465,230,20,13,K.green,true); body(s,'Implementation and testing can reveal usability or data-presentation issues that return to refinement.',123,493,1000,34,19);
}

// 23 — Use case diagram
{
 const s=slideBase('Software Design','UML Use Case Diagram',23,'Farmer interactions represented by the current application screens');
 const actor=box(s,'FARMER',90,333,160,68,K.goldPale,K.gold,19,K.deep,true,28);
 const labels=['Sign in','View dashboard','View crop recommendations','View market information','View forecasts and alerts','Open chat'];
 const top=183,gap=66,spine=338;
 line(s,250,367,spine,367,K.line,1.7); line(s,spine,top+25,spine,top+25+gap*5,K.line,1.7);
 labels.forEach((v,i)=>{const y=top+i*gap; const node=box(s,v,454,y,590,52,K.white,K.green,18,K.ink,false,28); line(s,spine,y+26,454,y+26,K.line,1.6);});
}

// 24 — Sequence diagram
{
 const s=slideBase('Software Design','UML Sequence Diagram: Requesting Information',24,'Example flow for viewing information from a configured service');
 const px=[92,384,696,1002], pw=[200,220,220,210];
 const actors=[['FARMER',K.goldPale],['MOBILE APP',K.mint],['SUPABASE',K.bluePale],['ML SERVICE',K.goldPale]];
 actors.forEach((a,i)=>{box(s,a[0],px[i],178,pw[i],54,a[1],i===2?K.blue:K.green,15,K.deep,true,10);line(s,px[i]+pw[i]/2,232,px[i]+pw[i]/2,590,K.line,1.2);});
 const messages=[
  [0,1,'Select feature',278,K.green],[1,2,'Request available data',339,K.blue],[2,1,'Return data (if available)',400,K.blue],[1,3,'Request prediction (configured)',461,K.gold],[3,1,'Return response (if available)',522,K.gold],[1,0,'Display result or empty state',583,K.green]
 ];
 messages.forEach(([a,b,label,y,color])=>{
  const x1=px[a]+pw[a]/2,x2=px[b]+pw[b]/2;
  line(s,Math.min(x1,x2),y,Math.max(x1,x2),y,color,1.8);
  const dir=x2>=x1?1:-1; s.shapes.add({geometry:'triangle',position:{left:x2-(dir>0?7:7),top:y-6,width:13,height:13,rotation:dir>0?90:270},fill:color,line:{fill:color,width:0}});
  addText(s,label,Math.min(x1,x2)+10,y-28,Math.abs(x2-x1)-20,22,13,K.muted,false,'center');
 });
 note(s,'The sequence represents a conceptual service request. Actual route behavior depends on application configuration and service availability.');
}

// 25 — Activity diagram
{
 const s=slideBase('Software Design','UML Activity Diagram: Viewing a Feature',25,'Unavailable data is represented as a clear state instead of a fabricated value');
 const start=s.shapes.add({geometry:'ellipse',position:{left:82,top:315,width:46,height:46},fill:K.green,line:{fill:K.green,width:1}});
 const a=box(s,'Choose a feature',179,289,185,92,K.white,K.green,19);
 const b=box(s,'Request available\ninformation',428,289,220,92,K.bluePale,K.blue,18);
 const c=box(s,'Response\navailable?',713,289,183,92,K.goldPale,K.gold,18);
 const d=box(s,'Display information',1005,202,190,78,K.mint,K.green,17);
 const e=box(s,'Show empty or\nunavailable state',1005,412,190,84,K.redPale,K.red,17,K.red,false);
 connect(s,start,a,{from:'right',to:'left'});connect(s,a,b);connect(s,b,c);connect(s,c,d,{from:'right',to:'left'});connect(s,c,e,{from:'right',to:'left',color:K.red});
 addText(s,'YES',928,212,56,21,12,K.green,true,'center'); addText(s,'NO',931,438,50,21,12,K.red,true,'center');
}

// 26 — Architecture (proposed system non-UML)
{
 const s=slideBase('Proposed System','AgriConnect System Architecture',26,'Mobile experience connected to configured data and prediction services');
 const f=box(s,'FARMER\nSelects a feature',75,322,190,98,K.goldPale,K.gold,19);
 const app=box(s,'MOBILE APPLICATION\nFlutter • Dart • Riverpod',348,293,278,156,K.mint,K.green,21);
 const db=box(s,'DATA & AUTHENTICATION\nSupabase\nConfigured application data',807,208,360,118,K.bluePale,K.blue,18);
 const ml=box(s,'PREDICTION SERVICE\nPython ML service\nConfigured endpoint',807,417,360,118,K.goldPale,K.gold,18);
 connect(s,f,app); connect(s,app,db,{arrow:false,color:K.blue}); connect(s,app,ml,{arrow:false,color:K.gold});
 addText(s,'Feature request',263,294,95,22,12,K.muted,false,'center');
 addText(s,'Configured data connection',644,178,158,22,12,K.blue,false,'center');
 addText(s,'Configured prediction connection',642,536,164,28,12,K.gold,false,'center');
 rect(s,92,581,1080,43,K.grayPale,'none',8); addText(s,'Node.js / Express backend code is also present in the project; this diagram does not assume it handles the current app request path.',108,586,1048,32,14,K.muted,false,'center');
}

// 27 — Modules
{
 const s=slideBase('Proposed System','Three Application Modules',27,'Each module maps to a group of farmer-facing features');
 const mods=[
  ['01','CROP DECISION SUPPORT','Displays crop recommendation information. The project report describes a weighted scoring approach; live recommendation quality needs separate validation.',K.green],
  ['02','MARKET & PRICE INFORMATION','Presents market information, price forecast and alert views. Forecast accuracy has not been independently established.',K.blue],
  ['03','DASHBOARD & COMMUNICATION','Provides a common entry point to app features and chat-related screens. Buyer cards are sample listings for demonstration.',K.gold]
 ];
 mods.forEach((m,i)=>{const x=86+i*376; rect(s,x,200,334,346,K.white,K.line,14); rect(s,x,200,334,8,m[3]); addText(s,m[0],x+22,224,60,36,22,m[3],true); heading(s,m[1],x+22,276,286,m[3]); body(s,m[2],x+22,321,286,180,18);});
 addText(s,'Demonstration scope: user interface and configured service connections; not a verified marketplace or an accuracy study.',100,584,1085,32,16,K.muted,false,'center');
}

// 28 — Results
{
 const s=slideBase('Results and Discussion','Prototype Demonstration and Verification',28,'Results summarize checks actually completed for this review');
 const results=[['BUILD','Debug APK built and installed on the Android emulator.'],['SCREENS','Sign-in, dashboard, crop recommendation, market, forecast, alert and chat-related screens reviewed.'],['TEST','One Flutter smoke test passed; targeted analyzer check reported clean for the reviewed screen.'],['DATA STATE','Unavailable price history is shown as an empty state rather than ₹0.'],['DEMO DATA','Buyer cards use sample listings; no real or verified buyers are represented.']];
 results.forEach((r,i)=>{const y=174+i*91; addText(s,String(i+1).padStart(2,'0'),94,y,55,38,22,i===4?K.gold:K.green,true); heading(s,r[0],162,y+1,185,i===4?K.gold:K.green); body(s,r[1],360,y-1,790,56,18); if(i<4)line(s,162,y+66,1152,y+66,K.line,1);});
 rect(s,94,631,1062,26,K.redPale,'none',8); addText(s,'These checks do not establish prediction accuracy, successful transactions or increased farmer income.',105,631,1040,25,13,K.red,true,'center');
}

// 29 — Conclusion
{
 const s=slideBase('Conclusion and Future Work','A Demonstrable Prototype; Validation Is the Next Step',29,'');
 heading(s,'Conclusion',92,184,480);
 body(s,'AgriConnect brings selected crop, market, forecast, alert and communication screens into one mobile application. The prototype demonstrates a connected interface and has been reviewed on an Android emulator.',92,220,480,138,21);
 heading(s,'Limitations',670,184,470,K.gold);
 body(s,'Sample buyer listings are not verified. Forecast accuracy, recommendation quality, real transactions and farmer outcomes have not been established.',670,220,470,138,21);
 line(s,92,392,1152,392,K.line,1.2);
 heading(s,'Future work',92,422,300,K.blue);
 body(s,'Validate data sources and model outputs; evaluate forecasts against suitable test data; conduct user testing with farmers; verify buyer information before real transactions; and test on additional devices and network conditions.',92,459,1040,112,20);
 rect(s,92,598,1060,50,K.deep,'none',10); addText(s,'AgriConnect is a foundation for agricultural decision support, with real-world use dependent on reliable data and validation.',110,605,1025,35,17,K.white,true,'center');
}

// 30 — Client satisfaction evidence
{
 const s=slideBase('Client Satisfaction Report','Client Feedback Evidence',30,'Required project evidence');
 rect(s,148,196,984,358,K.white,K.line,14);
 rect(s,148,196,984,10,K.gold);
 addText(s,'INSERT THE COMPLETED AND SIGNED CLIENT SATISFACTION REPORT',205,250,870,50,23,K.deep,true,'center');
 body(s,'The supplied project workbook does not contain a client satisfaction report. Attach the genuine scanned report in this space before final submission.',250,330,780,90,20,K.muted);
 addText(s,'Do not substitute an unsigned or invented feedback statement.',260,470,760,30,16,K.red,true,'center');
}

// 31-32 — References (all 12)
const refs=[
 'Ali, Z., Muhammad, A., Lee, N., Waqar, M., & Lee, S. W. (2025). Artificial intelligence for sustainable agriculture: A comprehensive review of AI-driven technologies in crop production. Sustainability, 17(5), 2281. https://doi.org/10.3390/su17052281',
 'Kiran, P. S., Abhinaya, G., Sruti, S., & Padhy, N. (2024). A machine learning-enabled system for crop recommendation. Engineering Proceedings, 67(1), 51. https://doi.org/10.3390/engproc2024067051',
 'Bouni, M., Hssina, B., Douzi, K., & Douzi, S. (2024). Integrated IoT approaches for crop recommendation and yield-prediction using machine-learning. IoT, 5(4), 634–649. https://doi.org/10.3390/iot5040028',
 'Sun, F., Meng, X., Zhang, Y., Wang, Y., Jiang, H., & Liu, P. (2023). Agricultural product price forecasting methods: A review. Agriculture, 13(9), 1671. https://doi.org/10.3390/agriculture13091671',
 'Theofilou, A., Nastis, S. A., Michailidis, A., Bournaris, T., & Mattas, K. (2025). Predicting prices of staple crops using machine learning: A systematic review of studies on wheat, corn, and rice. Sustainability, 17(12), 5456. https://doi.org/10.3390/su17125456',
 'Zhang, N., An, Q., Zhang, S., & Ma, H. (2025). Price prediction for fresh agricultural products based on a boosting ensemble algorithm. Mathematics, 13(1), 71. https://doi.org/10.3390/math13010071',
 'Li, B., & Lian, Y. (2025). A forecasting approach for wholesale market agricultural product prices based on combined residual correction. Applied Sciences, 15(10), 5575. https://doi.org/10.3390/app15105575',
 'Wang, H., Su, C., Hou, S., Jia, M., Tang, Q., & Guo, Y. (2026). A hybrid secondary-decomposition and intelligent-optimization framework for agricultural product price forecasting. Sustainability, 18(4), 2057. https://doi.org/10.3390/su18042057',
 'Senapaty, M. K., Ray, A., & Padhy, N. (2023). IoT-enabled soil nutrient analysis and crop recommendation model for precision agriculture. Computers, 12(3), 61. https://doi.org/10.3390/computers12030061',
 'Lahza, H., Kumar, K. R. N., Sreenivasa, B. R., Shawly, T., Alsheikhy, A. A., Hiremath, A. K., & Lahza, H. F. M. (2023). Optimization of crop recommendations using novel machine learning techniques. Sustainability, 15(11), 8836. https://doi.org/10.3390/su15118836',
 'Vidhya, K., George, S., Suresh, P., Brindha, D., & Jebaseeli, T. J. (2023). Agricultural farm production model for smart crop yield recommendations using machine learning techniques. Engineering Proceedings, 59(1), 20. https://doi.org/10.3390/engproc2023059020',
 'Senapaty, M. K., Ray, A., & Padhy, N. (2024). A decision support system for crop recommendation using machine learning classification algorithms. Agriculture, 14(8), 1256. https://doi.org/10.3390/agriculture14081256'
];
for(let part=0;part<2;part++){
 const s=slideBase('References',part===0?'Literature Sources (1–6)':'Literature Sources (7–12)',31+part,'MDPI papers cited in the literature review');
 const start=part*6;
 for(let i=0;i<6;i++){
  const y=164+i*81; addText(s,`${start+i+1}.`,88,y+2,42,25,15,K.green,true);
  body(s,refs[start+i],134,y,1032,67,15.5,K.ink);
 }
}

// 33 — Thank you
{
 const s=p.slides.add(); s.background.fill=K.deep;
 addText(s,'AGRICONNECT',80,206,1120,64,46,K.white,true,'center');
 rect(s,537,296,206,5,K.gold);
 addText(s,'Thank You',100,332,1080,72,38,K.white,true,'center');
 addText(s,'Questions and Discussion',100,416,1080,40,21,'#C7D9D0',false,'center');
 addText(s,'EPICS • REVIEW 2',100,635,1080,25,14,'#C7D9D0',true,'center');
}

if(p.slides.items.length!==33) throw new Error(`Expected 33 slides, got ${p.slides.items.length}`);
const candidate=path.join(build,'full_deck_candidate.pptx');
await (await PresentationFile.exportPptx(p)).save(candidate);
const result=await finalizePresentation({
 workspaceDir:workspace,candidatePath:candidate,finalPath,
 pythonExecutable:'C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],
 explicitTotalSlideCount:33,fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,
 receiptPath:path.join(build,'full_deck_validation.json'),
});
console.log(JSON.stringify({finalPath,slideCount:p.slides.items.length,font,finalized:result},null,2));
