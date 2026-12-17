-- Enable per-farmer in-app alert updates over Supabase Realtime.
do $$
begin
  if to_regclass('public.alerts') is null then
    raise exception 'public.alerts must exist before enabling alert Realtime';
  end if;

  if not exists (
    select 1
      from pg_publication_tables
     where pubname = 'supabase_realtime'
       and schemaname = 'public'
       and tablename = 'alerts'
  ) then
    alter publication supabase_realtime add table public.alerts;
  end if;
end;
$$;
