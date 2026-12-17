const axios = require('axios');
const supabase = require('../config/supabase');
const logger = require('../config/logger');

const BASE_URL = 'https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070';

async function syncPricesForState(state, commodity = null) {
  try {
    const apiKey = process.env.AGMARKNET_API_KEY;
    if (!apiKey) throw new Error('AGMARKNET_API_KEY is not configured');
    const params = {
      'api-key': apiKey,
      format: 'json',
      limit: 500,
      offset: 0,
    };
    if (state) params['filters[state]'] = state;
    if (commodity) params['filters[commodity]'] = commodity;

    const res = await axios.get(BASE_URL, { params, timeout: 15000 });
    const records = res.data?.records ?? [];
    if (!records.length) return 0;

    const BATCH = 100;
    let written = 0;
    for (let i = 0; i < records.length; i += BATCH) {
      const batch = records.slice(i, i + BATCH).map(r => {
        const isoDate = parseAgmarknetDate(r.arrival_date);
        if (!isoDate) return null;
        return {
          id: `${r.state}_${r.market}_${r.commodity}_${isoDate}`.replace(/[^a-zA-Z0-9_-]/g, '_'),
          commodity: r.commodity,
          market: r.market,
          state: r.state,
          district: r.district || '',
          min_price: parseFloat(r.min_price) || 0,
          max_price: parseFloat(r.max_price) || 0,
          modal_price: parseFloat(r.modal_price) || 0,
          unit: 'quintal',
          arrival_date: isoDate,
          source: 'agmarknet',
        };
      }).filter(Boolean);
      if (!batch.length) continue;

      const { error } = await supabase.from('market_prices').upsert(batch, { onConflict: 'id' });
      if (error) logger.error('Supabase upsert error:', error.message);
      else written += batch.length;
    }
    logger.info(`Synced ${written} records for ${state}`);
    return written;
  } catch (err) {
    logger.error(`Agmarknet sync failed for ${state}:`, err.message);
    return 0;
  }
}

// Agmarknet returns arrival_date as DD/MM/YYYY — Supabase's arrival_date column expects ISO YYYY-MM-DD.
function parseAgmarknetDate(raw) {
  if (typeof raw !== 'string') return null;
  const value = raw.trim();
  const isoMatch = value.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/);
  const slashMatch = value.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/);
  if (!isoMatch && !slashMatch) return null;
  const yearText = isoMatch ? isoMatch[1] : slashMatch[3];
  const monthText = isoMatch ? isoMatch[2] : slashMatch[2];
  const dayText = isoMatch ? isoMatch[3] : slashMatch[1];
  const day = Number(dayText);
  const month = Number(monthText);
  const year = Number(yearText);
  const date = new Date(Date.UTC(year, month - 1, day));
  if (date.getUTCFullYear() !== year || date.getUTCMonth() !== month - 1 || date.getUTCDate() !== day) return null;
  return `${yearText}-${monthText.padStart(2, '0')}-${dayText.padStart(2, '0')}`;
}

module.exports = { syncPricesForState };
