-- Keep the database allow-list aligned with the values emitted by the app.
alter table public.alerts
  drop constraint if exists alerts_type_check;

alter table public.alerts
  add constraint alerts_type_check
  check (upper(trim(type::text)) in (
    'PRICE_SPIKE',
    'PRICE_TARGET',
    'PRICE_BELOW_TARGET',
    'PRICE_RISE',
    'PRICE_DROP',
    'DEMAND_HIGH',
    'NEW_BUYER',
    'WEATHER'
  ));

