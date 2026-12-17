const fs = require('fs');
const path = require('path');

const out = __dirname;
const diagrams = [
  {
    file: '01_agmarknet_market_sync', title: 'Agmarknet Market Data Sync', category: 'Data ingestion',
    note: 'Server endpoint: POST /market/prices · Requires configured API and Supabase credentials',
    steps: [
      ['start', 'Start: sync request arrives'],
      ['process', 'Authenticate request using server secret or a valid Supabase bearer token'],
      ['process', 'Check AGMARKNET_API_KEY, SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are configured'],
      ['process', 'Build Agmarknet request: JSON format, limit 1–500, optional state and commodity filters'],
      ['process', 'Fetch records from the Agmarknet data.gov.in resource'],
      ['process', 'Normalize arrival date; parse min, max and modal prices; skip malformed rows'],
      ['process', 'Validate required commodity, market, state, date and positive modal price; generate stable row ID'],
      ['decision', 'Any valid rows returned, and newest observation is within 3 days?'],
      ['process', 'If newest data is older than 3 days or no valid rows exist, return error and stop; otherwise upsert with ID conflict merge'],
      ['result', 'Return saved-record count and newest arrival date']
    ]
  },
  {
    file: '02_market_latest_per_market', title: 'Latest Market Price Cards', category: 'Data selection',
    note: 'Flutter client reads Supabase market_prices; newest observations are processed first',
    steps: [
      ['start', 'Start with selected state, commodity and display limit'],
      ['process', 'Query market_prices ordered by arrival_date descending; fetch at least 1,000 rows or 10 × limit'],
      ['process', 'Normalize commodity names and apply the selected commodity filter'],
      ['process', 'Build grouping key: commodity + state + market'],
      ['decision', 'Have we seen this market grouping already?'],
      ['process', 'First row is the latest card. Second row becomes the prior modal price for change calculations'],
      ['process', 'Skip additional older rows; stop adding cards when the requested limit is reached'],
      ['result', 'Display one latest price card per commodity, state and market, with min/modal/max and prior price']
    ]
  },
  {
    file: '03_runtime_price_forecast', title: 'Runtime Price Forecast', category: 'Forecasting · active ML service endpoint',
    note: 'Important: the active /predict endpoint uses a capped linear trend and volatility band; it does not load the ARIMA pickle files',
    steps: [
      ['start', 'Input: commodity, state and forecast horizon (1–90 days)'],
      ['process', 'Read newest Supabase market_prices rows for the commodity/state (up to 500)'],
      ['decision', 'No rows for selected state?'],
      ['process', 'If yes, retry all states; if still empty, stop with no-history error; otherwise continue'],
      ['process', 'Discard invalid/non-positive prices; group remaining modal prices by arrival date and average each day'],
      ['process', 'Keep the latest 30 observed dates; latest daily mean is the current reference price'],
      ['process', 'Fit ordinary least-squares slope: x = days from first observation, y = daily mean price'],
      ['process', 'Daily rate = slope / current price, clipped to −2%…+2%; estimate volatility from inter-date daily returns'],
      ['process', 'For horizon h: forecast = current × (1 + daily rate)^h'],
      ['process', 'Uncertainty = volatility × √h × 1.65, clipped to 2%…25%; lower/upper = forecast × (1 ∓ uncertainty)'],
      ['result', 'Confidence = min(82%, 48% + 1.2% × observed dates); one-date reference estimate gets 20%']
    ]
  },
  {
    file: '04_mobile_price_fallback', title: 'Mobile Price Estimate Fallback', category: 'Forecasting · Flutter fallback',
    note: 'Used when the ML request fails and demo fallback is disabled; still based on stored market rows',
    steps: [
      ['start', 'ML forecast request fails or is not configured'],
      ['process', 'Fetch stored Supabase rows for commodity/state; if none, retry all states'],
      ['process', 'Group positive modal prices by arrival date and calculate each date’s average'],
      ['process', 'Use latest average as current price; calculate least-squares slope over elapsed calendar days'],
      ['process', 'Daily rate = slope / latest price, clipped to −2%…+2%'],
      ['process', 'For each requested future day h, estimate price = latest × (1 + daily rate)^h'],
      ['process', 'Band width = min(25%, 8% + 0.5% × h); create lower and upper values around estimate'],
      ['result', 'Return estimate with 45% confidence for multiple dates, 20% for one date, plus latest source date']
    ]
  },
  {
    file: '05_profit_advisor', title: 'Profit Advisor Decision Rules', category: 'Decision support',
    note: 'Advice is derived from forecasted price change; it is not a profit guarantee and does not include farm costs',
    steps: [
      ['start', 'Input: commodity and state'],
      ['process', 'Request a 14-day price forecast; read current price and day-7/day-14 values'],
      ['process', 'ROI₇ = (price₇ − current) / current × 100; ROI₁₄ = (price₁₄ − current) / current × 100'],
      ['decision', 'Rule 1: if ROI₁₄ > ROI₇ + 2 points AND ROI₁₄ > 3%, select HOLD 14 and stop; otherwise continue'],
      ['decision', 'Rule 2: if ROI₇ > 3%, select HOLD 7; otherwise select SELL NOW'],
      ['result', 'Return recommendation, rationale, forecast confidence and the two ROI outlook factors']
    ]
  },
  {
    file: '06_demand_activity_proxy', title: 'Market Activity Proxy', category: 'Demand screen',
    note: 'Agmarknet records prices and market arrivals, not buyer orders; this calculates an activity proxy, not measured demand',
    steps: [
      ['start', 'Input: commodity and optional state'],
      ['process', 'Fetch up to 1,000 newest market-price records; parse valid date, market, region and positive modal price'],
      ['process', 'Find newest observed date; count distinct markets on each available date'],
      ['process', 'Activity score = latest distinct-market count / maximum distinct-market count across observed dates'],
      ['process', 'Price signal = clamp(0.5 + 2 × price change, 0, 1); compare latest mean with the mean of up to 7 earlier dates'],
      ['decision', 'Price change above +2% → RISING; below −2% → FALLING; otherwise → STABLE'],
      ['process', 'Index = 0.65 × activity score + 0.35 × price signal'],
      ['process', 'Level: HIGH ≥ 0.70; MEDIUM ≥ 0.40; otherwise LOW. Create 7 displayed values from index and change'],
      ['process', 'For newest date, count distinct markets by region; rank top 5 and normalize by largest region count'],
      ['result', 'Return activity index, level, proxy trend, weekly curve, regional ranking and newest observation date']
    ]
  },
  {
    file: '07_crop_recommendation', title: 'Crop Suitability Ranking', category: 'Recommendation rules',
    note: 'Deterministic weighted matching rules; the score is not produced by a trained machine-learning classifier',
    steps: [
      ['start', 'Input: soil type, temperature, rainfall and season'],
      ['process', 'Load the crop suitability table and initialize each crop score to 0'],
      ['process', 'Add 0.35 if soil matches; add 0.25 if temperature is within crop range'],
      ['process', 'Add 0.25 if rainfall is within crop range; add 0.15 if season is supported'],
      ['process', 'Round each score to two decimals; maximum possible score is 1.00'],
      ['process', 'Sort all crop entries by score, highest first'],
      ['result', 'Return the top 5 crops with match score, growing duration, water need and suitability reason']
    ]
  },
  {
    file: '08_price_alert_evaluation', title: 'Price Alert Evaluation', category: 'Alert rules',
    note: 'Client checks active, untriggered alerts when the alerts list is loaded and market prices can be fetched',
    steps: [
      ['start', 'Load alerts from Supabase; keep active alerts with no triggered_at value'],
      ['process', 'Keep price-target and price-spike alert types; fetch up to 100 market price cards'],
      ['process', 'Match cards to the alert commodity'],
      ['decision', 'Target alert: any modal price ≥ target? Spike alert: any absolute delta ≥ 10%?'],
      ['process', 'If no match, leave alert pending. If matched, persist triggered_at in Supabase'],
      ['process', 'Update local alert state with the trigger time'],
      ['result', 'Show the alert as triggered; other alert types are not evaluated by this price rule']
    ]
  },
  {
    file: '09_analytics_aggregations', title: 'Analytics Aggregations', category: 'Reporting calculations',
    note: 'Summaries are computed from the market-price rows currently returned to the analytics screen',
    steps: [
      ['start', 'Load market-price records for analytics'],
      ['process', 'Group rows by commodity; compute mean, minimum and maximum modal price for each group'],
      ['process', 'Count rows per commodity; sort counts; show top 5 and combine remaining rows as “Other” for share chart'],
      ['process', 'Compute overall average modal price and distinct market count'],
      ['process', 'Choose the commodity with the largest average as “Highest Avg Price” summary'],
      ['decision', 'Is there more than one observation date per series?'],
      ['process', 'If enough dates, plot grouped price series. If not, show the screen’s insufficient-history state'],
      ['result', 'Render price averages, market-share distribution, summary cards and available trends']
    ]
  },
  {
    file: '10_voice_keyword_intent', title: 'Voice Query Keyword Routing', category: 'Voice helper fallback',
    note: 'Local rule-based intent routing; checks keywords rather than using a trained language model',
    steps: [
      ['start', 'Receive recognized speech text and selected language'],
      ['process', 'Convert query to lowercase'],
      ['decision', 'Contains a price keyword? Checks English, Hindi, Telugu, Tamil, Kannada and “rate” terms'],
      ['process', 'YES → GET_PRICE intent; select a localized canned price response'],
      ['decision', 'Otherwise, contains a crop keyword in supported language terms?'],
      ['process', 'YES → CROP_RECOMMENDATION intent and localized crop response'],
      ['process', 'If neither keyword group matches → MARKET_OVERVIEW intent and localized market response'],
      ['result', 'Return intent and response text; no semantic model inference is performed in this fallback']
    ]
  },
  {
    file: '11_arima_offline_training', title: 'Offline ARIMA Training and Backtest', category: 'Offline training artifacts · not the active forecast endpoint',
    note: 'Training script generates synthetic 200-day histories from seeded market anchors; runtime /predict currently uses the regression method in chart 03',
    steps: [
      ['start', 'Read curated commodity/state anchor prices from historical_data.py'],
      ['process', 'Generate synthetic history: anchor + slow drift + weekly cycle + seasonal cycle + random noise'],
      ['process', 'Split final 14 points as holdout; use earlier points for model selection'],
      ['process', 'ADF test chooses differencing d from 0–2 until p-value < 0.05 (or maximum d reached)'],
      ['process', 'Try ARIMA(p,d,q), p=0…3 and q=0…3 (excluding p=q=0); select lowest AIC'],
      ['process', 'Backtest holdout forecast; calculate MAPE, RMSE and naive persistence MAPE; run Ljung–Box residual check'],
      ['process', 'Refit selected order on the full synthetic series and save a joblib .pkl per commodity/state pair'],
      ['result', 'These are offline artifacts only: active api/price_prediction.py does not load the saved ARIMA models']
    ]
  },
  {
    file: '12_demo_mock_fallbacks', title: 'Demo Mock Data and Fallbacks', category: 'Demo-only paths',
    note: 'MockApiService is used only when app configuration selects mock mode or a specific fallback branch calls it',
    steps: [
      ['start', 'A mock-mode or explicit demo-fallback path is selected'],
      ['process', 'Market cards are generated from an in-code seed list with price variation; source is marked demo_data'],
      ['process', 'Price history and demand values are generated from seeded pseudo-random values; not fetched observations'],
      ['process', 'Profit advice comes from a fixed commodity map; unknown crops use a generic fixed example'],
      ['process', 'Crop results use the same weighted soil/temperature/rainfall/season scoring and sort by score'],
      ['process', 'Voice fallback classifies by keyword and returns prewritten localized responses'],
      ['result', 'Display demo outputs only when a mock/demo flag or fallback path activates them']
    ]
  },
  {
    file: '13_mobile_profit_fallback', title: 'Mobile Profit Estimate Fallback', category: 'Decision support · Flutter fallback',
    note: 'Used if the profit service request fails and ML demo fallback is disabled',
    steps: [
      ['start', 'Profit service fails; fetch stored commodity market rows from Supabase'],
      ['process', 'Build a 14-day mobile price estimate from grouped date averages and capped linear slope'],
      ['process', 'Current price = mean modal price for the latest stored arrival date'],
      ['process', 'Projected comparison price = forecast point for day 7'],
      ['process', 'ROI = (day-7 estimate − current price) / current price × 100'],
      ['decision', 'If ROI > 3%, recommend HOLD 7 days; otherwise recommend SELL NOW'],
      ['result', 'Return day-7 estimate, ROI, forecast confidence and an estimate label/source date']
    ]
  },
  {
    file: '14_mobile_demand_fallback', title: 'Mobile Market Activity Fallback', category: 'Demand screen · Flutter fallback',
    note: 'Simplified when demand service fails: counts market rows, does not use the backend price signal',
    steps: [
      ['start', 'Demand service fails; fetch stored commodity rows for selected state, retry all states if empty'],
      ['process', 'Group distinct market names by arrival date; find latest date and its market count'],
      ['process', 'Activity index = latest-date market count / maximum market count on any stored date'],
      ['process', 'Classify level: HIGH ≥ 0.70; MEDIUM ≥ 0.40; otherwise LOW'],
      ['process', 'Set trend to STABLE and repeat the same index for each of the 7 displayed days'],
      ['process', 'On latest date, group distinct market names by district (or state), rank top 5, normalize by top region count'],
      ['result', 'Return activity-only estimate, regional ranking and latest stored observation date']
    ]
  }
];

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
function wrap(text, max=66) {
  const words = text.split(/\s+/), lines=[]; let line='';
  for (const word of words) {
    if ((line+' '+word).trim().length > max && line) { lines.push(line); line=word; }
    else line=(line+' '+word).trim();
  }
  if (line) lines.push(line);
  return lines;
}
function svgFor(d, n) {
  const width=1500, nodeW=1120, center=750, left=(width-nodeW)/2;
  const top=220, gap=34, layout=[]; let y=top;
  for (const [type,text] of d.steps) {
    const lines=wrap(text, type==='decision'?48:70);
    const h=type==='start'||type==='result'?96:(type==='decision'?142:Math.max(96, 54+lines.length*27));
    layout.push({type,text,lines,y,h}); y+=h+gap;
  }
  const height=y+70;
  let s=`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}"><rect width="100%" height="100%" fill="#f3f7ec"/><rect x="0" y="0" width="1500" height="160" fill="#2f7b3b"/><text x="750" y="65" text-anchor="middle" font-family="Arial,sans-serif" font-size="21" font-weight="700" fill="#cde7cb">AGRICONNECT | FLOWCHART ${String(n).padStart(2,'0')}</text><text x="750" y="112" text-anchor="middle" font-family="Arial,sans-serif" font-size="38" font-weight="700" fill="#ffffff">${esc(d.title)}</text><text x="750" y="192" text-anchor="middle" font-family="Arial,sans-serif" font-size="19" fill="#53625a">${esc(d.note)}</text>`;
  layout.forEach((node,i)=>{
    const {type,lines,y,h}=node;
    if(i>0){const prev=layout[i-1]; const start=prev.y+prev.h+3, tip=y-8, base=y-22; s+=`<line x1="750" y1="${start}" x2="750" y2="${base}" stroke="#4c7d3d" stroke-width="4"/><polygon points="750,${tip} 741,${base} 759,${base}" fill="#4c7d3d"/>`;}
    let fill='#ffffff', stroke='#d8e2d1', x=left,w=nodeW;
    if(type==='start'){fill='#e2f1dd';stroke='#4c7d3d';x=330;w=840;}
    if(type==='decision'){fill='#fff4d5';stroke='#eba83e';w=890;x=305;}
    if(type==='result'){fill='#e2f1dd';stroke='#4c7d3d';}
    if(type==='decision'){
      const points=`${center},${y} ${x+w},${y+h/2} ${center},${y+h} ${x},${y+h/2}`;
      s+=`<polygon points="${points}" fill="${fill}" stroke="${stroke}" stroke-width="3"/>`;
    } else {
      const rx=type==='start'||type==='result'?46:22;
      s+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="3"/>`;
      s+=`<circle cx="${x+38}" cy="${y+35}" r="17" fill="${type==='result'?'#4c7d3d':'#e9f1e4'}"/><text x="${x+38}" y="${y+42}" text-anchor="middle" font-family="Arial,sans-serif" font-size="18" font-weight="700" fill="${type==='result'?'#ffffff':'#4c7d3d'}">${i+1}</text>`;
    }
    const maxLines=type==='decision'?3:5, shown=lines.slice(0,maxLines);
    const lineH=26, total=shown.length*lineH, startY=y+(h-total)/2+7;
    shown.forEach((line,j)=>s+=`<text x="${center}" y="${startY+j*lineH}" text-anchor="middle" font-family="Arial,sans-serif" font-size="${type==='decision'?23:22}" font-weight="${type==='decision'?700:500}" fill="#25312a">${esc(line)}</text>`);
    if(lines.length>maxLines) s+=`<text x="${center}" y="${y+h-16}" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#67746d">${esc(lines.slice(maxLines).join(' '))}</text>`;
  });
  s+=`<text x="750" y="${height-24}" text-anchor="middle" font-family="Arial,sans-serif" font-size="15" fill="#718076">AgriConnect · Prepared from project source code · ${esc(d.category)}</text></svg>`;
  return s;
}

for (let i=0;i<diagrams.length;i++) {
  fs.writeFileSync(path.join(out, diagrams[i].file+'.svg'), svgFor(diagrams[i], i+1), 'utf8');
}
const readme = `# AgriConnect algorithm flowcharts\n\nThis archive contains ${diagrams.length} detailed flowchart images, one per implemented algorithm or algorithmic path. Each chart is supplied as an SVG source and will also be supplied as a PNG export.\n\n## Index\n\n${diagrams.map((d,i)=>`${String(i+1).padStart(2,'0')}. **${d.title}** — ${d.category}. ${d.note}`).join('\n')}\n\n## Important implementation distinction\n\nThe current runtime price forecast in \`ml_service/api/price_prediction.py\` averages stored prices by date, fits a linear trend, caps the daily rate at ±2%, projects prices exponentially and builds a volatility band. It does **not** load the ARIMA pickle files. The ARIMA trainer in \`ml_service/training/train_arima.py\` creates synthetic histories from seeded anchor prices in \`ml_service/training/historical_data.py\`, evaluates candidate ARIMA orders, and saves offline model files.\n\nCrop matching is weighted rule scoring (soil 0.35, temperature 0.25, rainfall 0.25, season 0.15), not a trained crop classifier. Demand is inferred from market-record activity and price movement, not buyer orders. The mock/demo flowchart documents code paths that activate only under their mock/demo configuration or explicit fallback branches.\n\n## LaTeX use\n\nUpload the PNGs to Overleaf, then include an image with:\n\n\\begin{verbatim}\n\\begin{figure}[ht]\n  \\centering\n  \\includegraphics[width=0.9\\textwidth]{03_runtime_price_forecast.png}\n  \\caption{Runtime price forecast flow}\n\\end{figure}\n\\end{verbatim}\n`;
fs.writeFileSync(path.join(out,'README.md'), readme, 'utf8');
console.log(`Created ${diagrams.length} SVG flowcharts and README in ${out}`);
