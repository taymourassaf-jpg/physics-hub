-- Physics Hub: database setup for Supabase.
-- Paste this whole file into Supabase > SQL Editor > New query, then click Run.
-- It is safe to run more than once.

-- 1. Student and teacher profiles (one row per account)
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  full_name text,
  role text not null default 'student' check (role in ('student','teacher')),
  track text,
  doing text default '',
  state jsonb not null default '{}'::jsonb,
  last_active timestamptz default now(),
  created_at timestamptz default now()
);

-- 2. Course units (lessons, slides, videos, MCQ, FRQ and quiz banks)
create table if not exists public.units (
  id text primary key,
  data jsonb not null,
  updated_at timestamptz default now()
);

-- 3. Helper: is the signed-in user a teacher?
create or replace function public.is_teacher()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.profiles where id = auth.uid() and role = 'teacher');
$$;

-- 4. Create a profile automatically when someone signs up
create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, email, full_name)
  values (new.id, new.email, coalesce(new.raw_user_meta_data->>'full_name', ''))
  on conflict (id) do nothing;
  return new;
end;
$$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- 5. Privacy rules
alter table public.profiles enable row level security;
alter table public.units enable row level security;

drop policy if exists "read own profile or teacher reads all" on public.profiles;
create policy "read own profile or teacher reads all" on public.profiles
  for select to authenticated using (id = auth.uid() or public.is_teacher());

drop policy if exists "update own profile" on public.profiles;
create policy "update own profile" on public.profiles
  for update to authenticated using (id = auth.uid()) with check (id = auth.uid());

-- Students may only change these columns (never their role or email)
revoke update on public.profiles from authenticated, anon;
grant update (full_name, track, doing, state, last_active) on public.profiles to authenticated;
revoke insert, delete on public.profiles from authenticated, anon;
-- explicit table grants (newer projects don't always grant these by default)
grant usage on schema public to authenticated;
grant select on public.profiles, public.units to authenticated;
grant insert, update, delete on public.units to authenticated;
-- profiles for accounts created before this script ran
insert into public.profiles (id, email, full_name)
select id, email, coalesce(raw_user_meta_data->>'full_name', '') from auth.users
on conflict (id) do nothing;

drop policy if exists "signed-in users read units" on public.units;
create policy "signed-in users read units" on public.units
  for select to authenticated using (true);

drop policy if exists "teachers manage units" on public.units;
create policy "teachers manage units" on public.units
  for all to authenticated using (public.is_teacher()) with check (public.is_teacher());

-- 6. File storage for slides and videos (public links, teachers upload)
insert into storage.buckets (id, name, public, file_size_limit)
values ('media', 'media', true, 52428800)
on conflict (id) do update set public = true, file_size_limit = 52428800;

drop policy if exists "teachers upload media" on storage.objects;
create policy "teachers upload media" on storage.objects
  for insert to authenticated with check (bucket_id = 'media' and public.is_teacher());

drop policy if exists "teachers change media" on storage.objects;
create policy "teachers change media" on storage.objects
  for update to authenticated using (bucket_id = 'media' and public.is_teacher());

drop policy if exists "teachers delete media" on storage.objects;
create policy "teachers delete media" on storage.objects
  for delete to authenticated using (bucket_id = 'media' and public.is_teacher());
