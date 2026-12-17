const cron = require('node-cron');
const { syncMarketPrices } = require('./market_price.service');
const logger = require('../config/logger');

const STATES = [
  'Maharashtra', 'Punjab', 'Karnataka', 'Andhra Pradesh',
  'Telangana', 'Tamil Nadu', 'Uttar Pradesh', 'Rajasthan',
  'Gujarat', 'Kerala', 'West Bengal', 'Bihar',
];

// GitHub Actions is the scheduled sync owner. Enable this scheduler only in
// deployments that intentionally do not run the workflow, to avoid duplicate
// hourly requests and duplicate realtime database events.
if (process.env.MARKET_SYNC_CRON_ENABLED === 'true') {
  cron.schedule('0 * * * *', async () => {
    logger.info('=== Hourly market price sync started ===');
    let total = 0;
    for (const state of STATES) {
      try {
        const count = await syncMarketPrices(state, null);
        total += count;
        // Respect rate limits
        await new Promise(r => setTimeout(r, 1000));
      } catch (err) {
        logger.error(`Sync failed for ${state}:`, err.message);
      }
    }
    logger.info(`=== Hourly sync complete. Total: ${total} records ===`);
  }, { timezone: 'Asia/Kolkata' });

  logger.info('Backend market sync cron enabled (all configured states hourly, Asia/Kolkata)');
} else {
  logger.info('Backend market sync cron disabled; scheduled GitHub Actions workflow owns sync.');
}
