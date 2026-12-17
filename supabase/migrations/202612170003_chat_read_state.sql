-- Clear the current participant's unread badge and set incoming messages read.
create or replace function public.mark_chat_room_read(p_room_id uuid)
returns void
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_farmer_id uuid;
  v_buyer_id uuid;
begin
  if v_uid is null then
    raise exception 'Authentication required' using errcode = '42501';
  end if;

  select farmer_id, buyer_id into v_farmer_id, v_buyer_id
    from public.chat_rooms where id = p_room_id for update;
  if not found or (v_uid <> v_farmer_id and v_uid <> v_buyer_id) then
    raise exception 'Chat room not found or access denied' using errcode = '42501';
  end if;

  update public.chat_rooms
     set farmer_unread = case when v_uid = v_farmer_id then 0 else farmer_unread end,
         buyer_unread = case when v_uid = v_buyer_id then 0 else buyer_unread end
   where id = p_room_id;
  update public.messages
     set is_read = true, status = 'read'
   where room_id = p_room_id and sender_id <> v_uid and is_read = false;
end;
$$;

revoke all on function public.mark_chat_room_read(uuid) from public, anon;
grant execute on function public.mark_chat_room_read(uuid) to authenticated;

