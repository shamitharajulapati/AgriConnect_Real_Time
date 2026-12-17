const express = require('express');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');
const supabase = require('../config/supabase');

router.post('/register', verifySupabaseToken, async (req, res) => {
  const { name, state, district, crops, language } = req.body || {};
  if (!String(name || '').trim() || !String(state || '').trim() ||
      !String(district || '').trim() || !Array.isArray(crops) || crops.length === 0) {
    return res.status(400).json({ error: 'Name, state, district, and at least one crop are required.' });
  }
  try {
    const { data, error } = await supabase.from('farmers').upsert({
      id: req.user.uid,
      email: req.user.email,
      name: String(name).trim(),
      state: String(state).trim(),
      district: String(district).trim(),
      crops: crops.map(crop => String(crop).trim()).filter(Boolean),
      language: language || 'en',
      updated_at: new Date().toISOString(),
    }).select().single();
    if (error) throw error;
    return res.status(201).json({ profile: data, message: 'Profile saved successfully.' });
  } catch (error) {
    return res.status(500).json({ error: 'Could not save farmer profile.' });
  }
});

router.get('/profile', verifySupabaseToken, async (req, res) => {
  try {
    const { data, error } = await supabase.from('farmers').select('*')
      .eq('id', req.user.uid).maybeSingle();
    if (error) throw error;
    return res.json(data ? { uid: req.user.uid, ...data } : { uid: req.user.uid, profile: null });
  } catch (error) {
    return res.status(500).json({ error: 'Could not load farmer profile.' });
  }
});

module.exports = router;
