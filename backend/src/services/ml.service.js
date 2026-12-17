const axios = require('axios');
const env = require('../config/env');

async function callML(endpoint, data) {
  if (!env.ML_SERVICE_SECRET && env.NODE_ENV !== 'development') {
    throw new Error('ML_SERVICE_SECRET is not configured on the backend');
  }
  const res = await axios.post(`${env.ML_SERVICE_URL}${endpoint}`, data, {
    headers: env.ML_SERVICE_SECRET ? { 'X-Secret': env.ML_SERVICE_SECRET } : {},
    timeout: 30000,
  });
  return res.data;
}

module.exports = {
  getPricePrediction: (commodity, state, days) => callML('/predict', { commodity, state, days }),
  getCropRecommendation: (params) => callML('/crop-reco', params),
  getDemandForecast: (commodity, state) => callML('/demand', { commodity, state }),
};
