const express = require('express');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');
const { syncMarketPrices } = require('../services/market_price.service');
const supabase = require('../config/supabase');

function parseLimit(value) {
  if (value === undefined) return 50;
  if (typeof value !== 'string' || !/^\d+$/.test(value)) return null;
  const limit = Number(value);
  return Number.isSafeInteger(limit) && limit >= 1 && limit <= 500 ? limit : null;
}

// GET /api/market/prices — with filters
router.get('/prices', verifySupabaseToken, async (req, res) => {
  try {
    const { commodity, state } = req.query;
    const pageLimit = parseLimit(req.query.limit);
    if (pageLimit === null) return res.status(400).json({ error: 'limit must be an integer from 1 to 500' });
    let query = supabase
      .from('market_prices')
      .select('*')
      .not('source', 'in', '(seed_data,demo_data)')
      .order('arrival_date', { ascending: false })
      .limit(pageLimit);

    if (state && state !== 'All States') query = query.eq('state', state);
    if (commodity && commodity !== 'All')  query = query.eq('commodity', commodity);

    const { data, error } = await query;
    if (error) throw error;

    res.json({ data, count: data.length, source: data[0]?.source || 'unknown' });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// GET /api/market/prices/:state
router.get('/prices/:state', verifySupabaseToken, async (req, res) => {
  try {
    const { state } = req.params;
    const { commodity } = req.query;
    const pageLimit = parseLimit(req.query.limit);
    if (pageLimit === null) return res.status(400).json({ error: 'limit must be an integer from 1 to 500' });

    let query = supabase
      .from('market_prices')
      .select('*')
      .not('source', 'in', '(seed_data,demo_data)')
      .order('arrival_date', { ascending: false })
      .limit(pageLimit);

    if (state !== 'all') query = query.eq('state', state);
    if (commodity) query = query.eq('commodity', commodity);

    const { data, error } = await query;
    if (error) throw error;

    res.json({ data, count: data.length, state });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// POST /api/market/sync — manual trigger
router.post('/sync', verifySupabaseToken, async (req, res) => {
  try {
    const { state, commodity } = req.body;
    const count = await syncMarketPrices(state, commodity);
    res.json({ synced: count, state, commodity, message: `Synced ${count} records from available sources` });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// GET /api/market/commodities — list available commodities
router.get('/commodities', verifySupabaseToken, async (req, res) => {
  try {
    const { data, error } = await supabase
      .from('market_prices')
      .select('commodity')
      .not('source', 'in', '(seed_data,demo_data)')
      .order('commodity');
    if (error) throw error;
    const unique = [...new Set(data.map(r => r.commodity))];
    res.json({ data: unique });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

module.exports = router;
