const express = require('express');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');
const supabase = require('../config/supabase');

const cropNames = [
  'tomato', 'onion', 'wheat', 'potato', 'rice', 'cotton', 'maize', 'soybean',
  'टमाटर', 'प्याज', 'गेहूं', 'आलू', 'தக்காளி', 'வெங்காயம்', 'கோதுமை',
  'టమాటా', 'ఉల్లిపాయ', 'గోధుమ', 'ಟೊಮೇಟೊ', 'ಈರುಳ್ಳಿ',
];

function extractIntent(query) {
  const normalized = query.toLowerCase();
  const commodity = cropNames.find(name => normalized.includes(name));
  if (/price|rate|भाव|दाम|ధర|விலை|ಬೆಲೆ/.test(normalized)) {
    return { action: 'GET_PRICE', commodity: commodity || null };
  }
  if (/crop|फसल|पीक|పంట|பயிர்/.test(normalized)) {
    return { action: 'CROP_RECOMMENDATION' };
  }
  return { action: 'MARKET_OVERVIEW' };
}

// POST /api/voice/query
router.post('/query', verifySupabaseToken, async (req, res) => {
  const query = String(req.body?.query || '').trim();
  if (!query) return res.status(400).json({ error: 'query required' });

  const intent = extractIntent(query);
  try {
    if (intent.action === 'CROP_RECOMMENDATION') {
      return res.json({
        intent,
        answer: 'Enter your soil, season, rainfall, and state in Crop Recommendations to get a live, input-based result.',
        requiresInputs: true,
      });
    }

    let request = supabase
      .from('market_prices')
      .select('commodity,state,market,modal_price,unit,arrival_date,source')
      .not('source', 'in', '(seed_data,demo_data)')
      .order('arrival_date', { ascending: false })
      .limit(intent.commodity ? 500 : 100);
    if (intent.commodity) {
      const aliases = {
        tomato: ['Tomato', 'Tomatoes'],
        onion: ['Onion', 'Onions'],
        wheat: ['Wheat'],
        potato: ['Potato', 'Potatoes'],
        rice: ['Rice', 'Paddy'],
        cotton: ['Cotton'],
        maize: ['Maize', 'Corn'],
        soybean: ['Soybean', 'Soyabean'],
      };
      const terms = aliases[intent.commodity] || [intent.commodity];
      request = request.in('commodity', terms);
    }
    const { data, error } = await request;
    if (error) throw error;

    const recent = (data || []).filter(row => {
      const date = new Date(row.arrival_date);
      return Number.isFinite(date.valueOf()) && (Date.now() - date.getTime()) / 86400000 <= 3 && Number(row.modal_price) > 0;
    });
    if (!recent.length) {
      return res.status(503).json({ error: 'No market observation from the last three days is available for this request.' });
    }

    const newestDate = recent[0].arrival_date;
    const latest = recent.filter(row => row.arrival_date === newestDate);
    const lines = latest.slice(0, intent.commodity ? 5 : 3).map(row =>
      `${row.commodity} in ${row.market}, ${row.state}: ₹${Number(row.modal_price).toFixed(0)}/${row.unit || 'quintal'} (observed ${row.arrival_date})`,
    );
    return res.json({
      intent,
      answer: lines.join('\n'),
      dataSource: 'Agmarknet market observations',
      lastObservedDate: newestDate,
    });
  } catch (error) {
    return res.status(502).json({ error: 'Live market information could not be loaded.' });
  }
});

module.exports = router;
