-- Send chat messages atomically and prevent participants from editing each
-- other's messages or arbitrary room metadata through direct table updates.
create or replace function public.send_chat_message(p_room_id uuid, p_text text)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_farmer_id uuid;
  v_buyer_id uuid;
  v_message public.messages%rowtype;
begin
  if v_uid is null then
    raise exception 'Authentication required' using errcode = '42501';
  end if;
  if p_text is null or length(trim(p_text)) = 0 or length(p_text) > 4000 then
    raise exception 'Message must contain 1 to 4000 characters' using errcode = '22023';
  end if;

  select farmer_id, buyer_id
    into v_farmer_id, v_buyer_id
    from public.chat_rooms
   where id = p_room_id
   for update;

  if not found or (v_uid <> v_farmer_id and v_uid <> v_buyer_id) then
    raise exception 'Chat room not found or access denied' using errcode = '42501';
  end if;

  insert into public.messages (room_id, sender_id, text, is_read, status)
  values (p_room_id, v_uid, trim(p_text), false, 'sent')
  returning * into v_message;

  update public.chat_rooms
     set last_message = trim(p_text),
         last_message_time = now(),
         farmer_unread = case when v_uid = v_buyer_id then coalesce(farmer_unread, 0) + 1 else farmer_unread end,
         buyer_unread = case when v_uid = v_farmer_id then coalesce(buyer_unread, 0) + 1 else buyer_unread end
   where id = p_room_id;

  return to_jsonb(v_message);
end;
$$;

revoke all on function public.send_chat_message(uuid, text) from public, anon;
grant execute on function public.send_chat_message(uuid, text) to authenticated;

drop policy if exists "Participants update chat_rooms" on public.chat_rooms;
drop policy if exists "Room participants insert messages" on public.messages;
drop policy if exists "Room participants update messages" on public.messages;
revoke update on public.chat_rooms from authenticated;
revoke insert, update on public.messages from authenticated;

