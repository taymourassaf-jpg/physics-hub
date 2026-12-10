-- Run this once in Supabase > SQL Editor if the site says "Couldn't load your account".
-- 1) Create a profile for any account that signed up before schema.sql ran.
insert into public.profiles (id, email, full_name)
select id, email, coalesce(raw_user_meta_data->>'full_name', '')
from auth.users
on conflict (id) do nothing;

-- 2) Make sure signed-in users are allowed to use the tables (row rules still apply).
grant usage on schema public to authenticated;
grant select on public.profiles, public.units to authenticated;
grant insert, update, delete on public.units to authenticated;
grant update (full_name, track, doing, state, last_active) on public.profiles to authenticated;

-- 3) Make yourself the teacher (put your own sign-up email here).
-- update public.profiles set role = 'teacher' where email = 'YOUR EMAIL';

-- 4) Check: this should list your account with role = teacher.
select email, role from public.profiles;
