const express = require('express');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');
const supabase = require('../config/supabase');

const isUuid = value => typeof value === 'string' &&
  /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(value);

router.get('/rooms', verifySupabaseToken, async (req, res) => {
  try {
    const { data, error } = await supabase.from('chat_rooms').select('*')
      .or(`farmer_id.eq.${req.user.uid},buyer_id.eq.${req.user.uid}`)
      .order('last_message_time', { ascending: false });
    if (error) throw error;
    const rooms = (data || []).map(room => {
      const isFarmer = room.farmer_id === req.user.uid;
      return {
        roomId: room.id,
        otherUserId: isFarmer ? room.buyer_id : room.farmer_id,
        otherUserName: room.other_user_name || (isFarmer ? 'Buyer' : 'Farmer'),
        otherUserRole: isFarmer ? 'Buyer' : 'Farmer',
        lastMessage: room.last_message || '',
        unreadCount: isFarmer ? room.farmer_unread || 0 : room.buyer_unread || 0,
        lastMessageTime: room.last_message_time,
        cropTopic: room.crop_topic || null,
      };
    });
    return res.json({ data: rooms });
  } catch (error) {
    return res.status(500).json({ error: 'Could not load chat rooms.' });
  }
});

router.post('/rooms', verifySupabaseToken, async (req, res) => {
  const buyerUID = req.body?.buyerUID;
  if (!isUuid(buyerUID) || buyerUID === req.user.uid) {
    return res.status(400).json({ error: 'A valid buyer account is required.' });
  }
  try {
    const { data: existing, error: lookupError } = await supabase.from('chat_rooms')
      .select('*')
      .or(`and(farmer_id.eq.${req.user.uid},buyer_id.eq.${buyerUID}),and(farmer_id.eq.${buyerUID},buyer_id.eq.${req.user.uid})`)
      .limit(1).maybeSingle();
    if (lookupError) throw lookupError;
    if (existing) return res.json({ roomId: existing.id, createdAt: existing.created_at, existing: true });

    const { data, error } = await supabase.from('chat_rooms').insert({
      farmer_id: req.user.uid,
      buyer_id: buyerUID,
      other_user_name: String(req.body?.otherUserName || 'Buyer').slice(0, 100),
      crop_topic: req.body?.cropTopic ? String(req.body.cropTopic).slice(0, 80) : null,
      last_message: '',
      last_message_time: new Date().toISOString(),
      farmer_unread: 0,
      buyer_unread: 0,
    }).select('id,created_at').single();
    if (error) throw error;
    return res.status(201).json({ roomId: data.id, createdAt: data.created_at, existing: false });
  } catch (error) {
    return res.status(500).json({ error: 'Could not create chat room.' });
  }
});

module.exports = router;
