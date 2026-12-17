-- Persist farmer price alerts when a fresh Agmarknet market row is synced.
-- Apply once in Supabase SQL Editor (or through the project's migration flow).

create or replace function public.normalize_alert_commodity(value text)
returns text
language sql
immutable
as $$
  select case regexp_replace(lower(trim(coalesce(value, ''))), '[^a-z]', '', 'g')
    when 'chilli' then 'chillies'
    when 'chili' then 'chillies'
    when 'chilis' then 'chillies'
    when 'tomatoes' then 'tomato'
    when 'onions' then 'onion'
    when 'potatoes' then 'potato'
    when 'soyabean' then 'soybean'
    when 'soyabeans' then 'soybean'
    when 'soybean' then 'soybean'
    when 'soybeans' then 'soybean'
    when 'soya bean' then 'soybean'
    else regexp_replace(lower(trim(coalesce(value, ''))), '[^a-z]', '', 'g')
  end;
$$;

-- Preserve Agmarknet product dimensions so alerts compare like-for-like rows.
alter table public.market_prices
  add column if not exists variety text not null default '',
  add column if not exists grade text not null default '';

-- Extend the existing type allow-list so the mobile app can save directional
-- price alerts while retaining all previously supported alert types.
alter table public.alerts
  drop constraint if exists alerts_type_check;

alter table public.alerts
  add constraint alerts_type_check
  check (upper(type) in (
    'PRICE_SPIKE',
    'PRICE_TARGET',
    'PRICE_BELOW_TARGET',
    'PRICE_RISE',
    'PRICE_DROP',
    'DEMAND_HIGH',
    'NEW_BUYER',
    'WEATHER'
  ));

create or replace function public.trigger_farmer_market_price_alerts()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  v_previous_price numeric;
  v_change_percent numeric;
  v_alert record;
  v_message text;
begin
  if lower(coalesce(new.source, '')) <> 'agmarknet'
     or new.modal_price is null
     or new.modal_price <= 0
     or new.arrival_date < current_date - 3 then
    return new;
  end if;

  select mp.modal_price
    into v_previous_price
    from public.market_prices mp
   where public.normalize_alert_commodity(mp.commodity) = public.normalize_alert_commodity(new.commodity)
     and lower(mp.state) = lower(new.state)
     and lower(mp.market) = lower(new.market)
     and coalesce(lower(trim(mp.variety)), '') = coalesce(lower(trim(new.variety)), '')
     and coalesce(lower(trim(mp.grade)), '') = coalesce(lower(trim(new.grade)), '')
     and mp.arrival_date < new.arrival_date
     and mp.modal_price > 0
     and lower(coalesce(mp.source, '')) = 'agmarknet'
   order by mp.arrival_date desc
   limit 1;

  if v_previous_price is not null and v_previous_price > 0 then
    v_change_percent := ((new.modal_price - v_previous_price) / v_previous_price) * 100;
  end if;

  for v_alert in
    select a.id, a.type, a.commodity, a.target_price
      from public.alerts a
      join public.farmers f on f.id = a.farmer_id
     where a.is_active = true
       and a.triggered_at is null
       and public.normalize_alert_commodity(a.commodity) = public.normalize_alert_commodity(new.commodity)
       and lower(trim(f.state)) = lower(trim(new.state))
       and new.arrival_date > (a.created_at at time zone 'Asia/Kolkata')::date
  loop
    if (v_alert.type = 'PRICE_RISE' and v_change_percent >= 10)
       or (v_alert.type = 'PRICE_DROP' and v_change_percent <= -10)
       or (v_alert.type = 'PRICE_SPIKE' and abs(v_change_percent) >= 15)
       or (v_alert.type = 'PRICE_TARGET'
           and v_alert.target_price is not null
           and new.modal_price >= v_alert.target_price)
       or (v_alert.type = 'PRICE_BELOW_TARGET'
           and v_alert.target_price is not null
           and new.modal_price <= v_alert.target_price) then
      v_message := format(
        '%s price is ₹%s/quintal in %s, %s (observed %s; change %s%%)',
        new.commodity,
        trim(to_char(new.modal_price, 'FM999999999990.00')),
        new.market,
        new.state,
        new.arrival_date,
        coalesce(to_char(v_change_percent, 'FM999990.0'), 'not available')
      );

      update public.alerts
         set triggered_at = now(),
             message = v_message,
             is_read = false,
             is_active = false
       where id = v_alert.id
         and triggered_at is null;
    end if;
  end loop;

  return new;
end;
$$;

drop trigger if exists market_price_alerts_after_sync on public.market_prices;
create trigger market_price_alerts_after_sync
after insert or update on public.market_prices
for each row
execute function public.trigger_farmer_market_price_alerts();
