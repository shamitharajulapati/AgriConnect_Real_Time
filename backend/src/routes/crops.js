const express = require('express');
const axios = require('axios');
const router = express.Router();
const { verifySupabaseToken } = require('../middleware/auth');

router.get('/weather', verifySupabaseToken, async (req, res) => {
  const latitude = Number(req.query.lat);
  const longitude = Number(req.query.lng);
  if (!Number.isFinite(latitude) || !Number.isFinite(longitude)) {
    return res.status(400).json({ error: 'Valid latitude and longitude are required.' });
  }
  try {
    const response = await axios.get('https://api.open-meteo.com/v1/forecast', {
      params: {
        latitude,
        longitude,
        current: 'temperature_2m,relative_humidity_2m,precipitation,weather_code',
        daily: 'precipitation_sum',
        forecast_days: 1,
        timezone: 'auto',
      },
      timeout: 12000,
    });
    const current = response.data?.current;
    if (!current) throw new Error('Weather provider returned no current conditions.');
    return res.json({
      temperature: current.temperature_2m,
      humidity: current.relative_humidity_2m,
      rainfall: current.precipitation,
      dailyRainfall: response.data?.daily?.precipitation_sum?.[0] ?? null,
      description: 'Weather code ' + current.weather_code,
      observedAt: current.time,
      lat: latitude,
      lng: longitude,
    });
  } catch (error) {
    return res.status(502).json({ error: 'Live weather is currently unavailable.' });
  }
});

router.get('/list', verifySupabaseToken, async (req, res) => {
  const crops = ['Tomato', 'Onion', 'Potato', 'Wheat', 'Rice', 'Cotton', 'Chillies', 'Soybean', 'Maize', 'Sugarcane'];
  res.json({ data: crops });
});

module.exports = router;
