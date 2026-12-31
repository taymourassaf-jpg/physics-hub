-- Physics Hub: teacher approves new students (run once in Supabase > SQL Editor). Safe to run again.
-- Everyone who has already signed up stays approved; new sign-ups start as 'pending'.
alter table public.profiles add column if not exists status text not null default 'approved';
alter table public.profiles alter column status set default 'pending';
alter table public.profiles drop constraint if exists profiles_status_check;
alter table public.profiles add constraint profiles_status_check check (status in ('pending','approved','rejected'));
update public.profiles set status = 'approved' where role = 'teacher';

create or replace function public.is_approved()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profiles where id = auth.uid() and (status = 'approved' or role = 'teacher'));
$$;

-- only approved students (and teachers) can read lessons and send messages
drop policy if exists "signed-in users read units" on public.units;
create policy "signed-in users read units" on public.units
  for select to authenticated using (public.is_approved());
drop policy if exists "send in own thread or teacher" on public.messages;
create policy "send in own thread or teacher" on public.messages
  for insert to authenticated with check (
    sender = auth.uid() and public.is_approved()
    and (student = auth.uid() or public.is_teacher())
    and (image is null or split_part(image, '/', 1) = student::text));

-- students can't change their own status (it is not in their column grants); teachers use this:
create or replace function public.set_status(target uuid, new_status text)
returns text language plpgsql security definer set search_path = public as $$
begin
  if not public.is_teacher() then raise exception 'Only a teacher can approve accounts'; end if;
  if new_status not in ('pending','approved','rejected') then raise exception 'Unknown status'; end if;
  update public.profiles set status = new_status where id = target and role <> 'teacher';
  if not found then raise exception 'No such student account'; end if;
  return new_status;
end;
$$;
revoke all on function public.set_status(uuid, text) from public, anon;
grant execute on function public.set_status(uuid, text) to authenticated;
notify pgrst, 'reload schema';
select status, count(*) from public.profiles group by status;
