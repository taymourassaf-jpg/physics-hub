# Physics Hub

A free physics learning website for Grades 9–12: General Physics, AP Physics 1, 2, C: Mechanics, C: E&M, and IB Physics SL/HL.
Students sign up with their email and a password, pick their course, and work through lessons, slides, videos,
multiple-choice and free-response practice with instant correction, and timed quizzes with a grade and feedback.
Teachers add content and see who is working in the Class view.

It is a static site (no build step) that uses [Supabase](https://supabase.com) for sign-in, data and file storage.

## Set up

1. **Create a Supabase project** (free) at supabase.com.
2. **Create the database:** in Supabase, open *SQL Editor → New query*, paste all of `supabase/schema.sql`, click *Run*.
   Then do the same with `supabase/seed.sql` to load the starter units.
3. **Connect the site:** in Supabase, open *Project Settings → API*. Copy the *Project URL* and the *anon public* key into `config.js`.
   Never put the `service_role` key in this repository.
4. **Set the website address in Supabase:** *Authentication → URL Configuration* → set *Site URL* to the site's address,
   and add the same address under *Redirect URLs*. This makes confirmation and password-reset emails link back to the site.
5. **Email limits:** Supabase's built-in email sender only sends a few emails per hour, which is meant for testing.
   For a class, either turn off *Authentication → Sign In / Providers → Email → Confirm email*, or add your own email
   provider under *Authentication → Emails → SMTP Settings*.
6. **Make yourself the teacher:** sign up on the site, then run this in the SQL Editor with your email:
   ```sql
   update public.profiles set role = 'teacher' where email = 'you@example.com';
   ```
   Reload the site. You'll see *Add or edit content* and the *Class* view.

## Who can see what

- Students can read all units and only their own progress. They can't change their role.
- Teachers can read every student's progress and add, edit or delete units and uploads.
- Uploaded slides and videos are stored in a public `media` bucket, so anyone with a file's link can open it.

## Content credits

Lessons and questions were written for this hub. Videos link to Crash Course Physics on YouTube.
Reading links go to OpenStax (CC BY 4.0 / CC BY-NC-SA 4.0) and PhET Interactive Simulations, University of Colorado Boulder.
`vendor/supabase.js` is supabase-js 2.119.2 (MIT licence, see `vendor/SUPABASE-LICENSE`).
