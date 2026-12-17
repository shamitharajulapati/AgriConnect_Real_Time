const express = require('express');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');
const supabase = require('../config/supabase');

const ALLOWED_TYPES = new Set([
  'PRICE_SPIKE', 'PRICE_TARGET', 'PRICE_BELOW_TARGET', 'PRICE_RISE',
  'PRICE_DROP', 'DEMAND_HIGH', 'NEW_BUYER', 'WEATHER',
]);

router.use(verifySupabaseToken);

router.get('/', async (req, res) => {
  try {
    let query = supabase.from('alerts').select('*')
      .eq('farmer_id', req.user.uid)
      .order('created_at', { ascending: false }).limit(100);
    if (req.query.unreadOnly === 'true') query = query.eq('is_read', false);
    const { data, error } = await query;
    if (error) throw error;
    return res.json({ data: data || [] });
  } catch (error) {
    return res.status(500).json({ error: 'Could not load alerts.' });
  }
});

router.post('/', async (req, res) => {
  const type = String(req.body?.type || '').toUpperCase();
  const commodity = String(req.body?.commodity || '').trim();
  const targetPrice = req.body?.targetPrice == null ? null : Number(req.body.targetPrice);
  if (!ALLOWED_TYPES.has(type) || !commodity || commodity.length > 80) {
    return res.status(400).json({ error: 'A valid alert type and commodity are required.' });
  }
  if ((type === 'PRICE_TARGET' || type === 'PRICE_BELOW_TARGET') &&
      (!Number.isFinite(targetPrice) || targetPrice <= 0)) {
    return res.status(400).json({ error: 'Target price must be greater than zero.' });
  }

  try {
    const message = type === 'PRICE_RISE' ? `Alert when ${commodity} price rises by 10% or more`
      : type === 'PRICE_DROP' ? `Alert when ${commodity} price falls by 10% or more`
      : type === 'PRICE_TARGET' ? `Alert when ${commodity} reaches or rises above ₹${targetPrice}/qtl`
      : type === 'PRICE_BELOW_TARGET' ? `Alert when ${commodity} falls to or below ₹${targetPrice}/qtl`
      : `Alert for ${type.toLowerCase().replaceAll('_', ' ')} on ${commodity}`;
    const { data, error } = await supabase.from('alerts').insert({
      farmer_id: req.user.uid, type, commodity, target_price: targetPrice,
      message, is_read: false, is_active: true,
    }).select().single();
    if (error) throw error;
    return res.status(201).json({ alert: data, message: 'Alert created.' });
  } catch (error) {
    return res.status(500).json({ error: 'Could not save alert.' });
  }
});

router.delete('/:id', async (req, res) => {
  try {
    const { data, error } = await supabase.from('alerts').delete()
      .eq('id', req.params.id).eq('farmer_id', req.user.uid).select('id').maybeSingle();
    if (error) throw error;
    if (!data) return res.status(404).json({ error: 'Alert not found.' });
    return res.json({ message: 'Alert deleted.' });
  } catch (error) {
    return res.status(500).json({ error: 'Could not delete alert.' });
  }
});

module.exports = router;
