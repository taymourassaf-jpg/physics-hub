-- Pictures in student-teacher messages. Run after messages.sql. Safe to run more than once.
alter table public.messages add column if not exists image text;
alter table public.messages drop constraint if exists messages_body_check;
alter table public.messages add constraint messages_body_check
  check (char_length(body) <= 4000 and (char_length(body) > 0 or image is not null));
grant insert (student, body, image) on public.messages to authenticated;

drop policy if exists "send in own thread or teacher" on public.messages;
create policy "send in own thread or teacher" on public.messages
  for insert to authenticated with check (
    sender = auth.uid() and (student = auth.uid() or public.is_teacher())
    and (image is null or split_part(image, '/', 1) = student::text));

-- Private bucket: each picture sits in its student's folder; only that student and teachers can open it.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('chat', 'chat', false, 5242880, array['image/jpeg','image/png','image/webp'])
on conflict (id) do update set public = false, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;

drop policy if exists "chat pictures read" on storage.objects;
create policy "chat pictures read" on storage.objects for select to authenticated
  using (bucket_id = 'chat' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_teacher()));
drop policy if exists "chat pictures upload" on storage.objects;
create policy "chat pictures upload" on storage.objects for insert to authenticated
  with check (bucket_id = 'chat' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_teacher()));

notify pgrst, 'reload schema';
select 'chat pictures ready' as status;
