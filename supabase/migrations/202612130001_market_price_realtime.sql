-- Publish market price changes so the mobile forecast can refresh after sync.
-- Safe when the table was already added to supabase_realtime manually.
do $$
begin
  if not exists (
    select 1
    from pg_publication_tables
    where pubname = 'supabase_realtime'
      and schemaname = 'public'
      and tablename = 'market_prices'
  ) then
    alter publication supabase_realtime add table public.market_prices;
  end if;
end
$$;
