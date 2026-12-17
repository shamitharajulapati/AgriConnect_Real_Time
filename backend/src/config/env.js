const { z } = require('zod');

const envSchema = z.object({
  PORT: z.string().default('3000'),
  NODE_ENV: z.enum(['development', 'test', 'staging', 'production']).default('development'),
  AGMARKNET_API_KEY: z.string().min(1).optional(),
  OPENWEATHER_KEY: z.string().min(1).optional(),
  ML_SERVICE_URL: z.string().url().default('http://localhost:5000'),
  ML_SERVICE_SECRET: z.string().min(16).optional(),
  GOOGLE_MAPS_KEY: z.string().min(1).optional(),
  FIREBASE_PROJECT_ID: z.string().default('agri-connect-dev'),
});

const parsed = envSchema.safeParse(process.env);
if (parsed.success) {
  module.exports = parsed.data;
} else if (process.env.NODE_ENV === 'production') {
  console.error('Invalid env vars:', parsed.error.format());
  process.exit(1);
} else {
  // Keep valid settings when one optional development setting is malformed.
  // Parse each field independently so a bad URL/key cannot silently reset all
  // other configured backend values to defaults.
  const defaults = envSchema.parse({});
  const resolved = { ...defaults };
  for (const key of Object.keys(envSchema.shape)) {
    if (process.env[key] === undefined) continue;
    const field = envSchema.shape[key].safeParse(process.env[key]);
    if (field.success) resolved[key] = field.data;
    else console.warn(`Ignoring invalid environment variable: ${key}`);
  }
  module.exports = resolved;
}
