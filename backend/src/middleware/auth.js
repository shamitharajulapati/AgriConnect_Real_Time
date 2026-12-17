const supabase = require('../config/supabase');

// Validate the caller's Supabase access token with Supabase Auth. Never infer
// identity from token contents: every protected route must receive a real user.
const verifySupabaseToken = async (req, res, next) => {
  const authorization = req.headers.authorization || '';
  const match = authorization.match(/^Bearer\s+(\S+)$/i);
  if (!match) {
    return res.status(401).json({ error: 'A valid bearer token is required.' });
  }

  try {
    const { data, error } = await supabase.auth.getUser(match[1]);
    if (error || !data?.user) {
      return res.status(401).json({ error: 'Your sign-in is invalid or expired.' });
    }

    req.user = {
      uid: data.user.id,
      id: data.user.id,
      email: data.user.email,
      role: data.user.role,
    };
    return next();
  } catch (error) {
    const status = Number(error.status || error.statusCode);
    if (status === 401 || status === 403) {
      return res.status(401).json({ error: 'Your sign-in is invalid or expired.' });
    }
    return res.status(503).json({ error: 'Authentication service is unavailable.' });
  }
};

module.exports = { verifySupabaseToken };
