// Keep backend route tests independent from live Supabase credentials/network.
jest.mock('../src/config/supabase', () => {
  const rows = [{
    id: 'test-market-price',
    commodity: 'Tomato',
    market: 'Test Market',
    state: 'Maharashtra',
    min_price: 1200,
    modal_price: 1500,
    max_price: 1800,
    arrival_date: new Date().toISOString().slice(0, 10),
    source: 'test',
  }];

  const query = {
    select: jest.fn(() => query),
    order: jest.fn(() => query),
    limit: jest.fn(() => query),
    not: jest.fn(() => query),
    in: jest.fn(() => query),
    eq: jest.fn(() => query),
    upsert: jest.fn(async () => ({ error: null })),
    then: (resolve, reject) => Promise.resolve({ data: rows, error: null }).then(resolve, reject),
  };

  return {
    from: jest.fn(() => query),
    auth: {
      // Protected route tests use a deliberately fake token. Keep token
      // verification deterministic and offline in CI; production still calls
      // Supabase Auth through the real client.
      getUser: jest.fn(async token => token === 'mock_valid_token_123456'
        ? {
            data: {
              user: {
                id: 'test-user',
                email: 'test@example.com',
                role: 'authenticated',
              },
            },
            error: null,
          }
        : { data: { user: null }, error: { status: 401 } }),
    },
  };
});
