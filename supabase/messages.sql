-- Private messages between each student and the teacher. Safe to run more than once.
create table if not exists public.messages (
  id bigint generated always as identity primary key,
  student uuid not null references public.profiles(id) on delete cascade,
  sender uuid not null default auth.uid() references public.profiles(id) on delete cascade,
  body text not null check (char_length(body) between 1 and 4000),
  created_at timestamptz not null default now(),
  read_at timestamptz
);
create index if not exists messages_student_idx on public.messages (student, created_at);
alter table public.messages enable row level security;

drop policy if exists "read own thread or teacher" on public.messages;
create policy "read own thread or teacher" on public.messages
  for select to authenticated using (student = auth.uid() or public.is_teacher());
drop policy if exists "send in own thread or teacher" on public.messages;
create policy "send in own thread or teacher" on public.messages
  for insert to authenticated with check (sender = auth.uid() and (student = auth.uid() or public.is_teacher()));
drop policy if exists "mark received messages read" on public.messages;
create policy "mark received messages read" on public.messages
  for update to authenticated using ((student = auth.uid() or public.is_teacher()) and sender <> auth.uid())
  with check (student = auth.uid() or public.is_teacher());

revoke all on public.messages from anon, authenticated;
grant select on public.messages to authenticated;
grant insert (student, body) on public.messages to authenticated;
grant update (read_at) on public.messages to authenticated;

notify pgrst, 'reload schema';
select 'messages ready' as status;
