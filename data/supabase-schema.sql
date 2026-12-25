-- Nusantara Quest — skema Supabase
-- Jalankan di Supabase Dashboard > SQL Editor > New query > Run.

create table if not exists public.profiles (
  id uuid primary key references auth.users (id) on delete cascade,
  username text not null unique,
  avatar text not null default 'cewek-1',
  xp integer not null default 0,
  level integer not null default 1,
  title text not null default 'Penjelajah Pemula',
  avatar_changed_at timestamptz,
  username_changed_at timestamptz,
  created_at timestamptz not null default now()
);

create table if not exists public.scores (
  id bigint generated always as identity primary key,
  user_id uuid not null references public.profiles (id) on delete cascade,
  game text not null check (game in ('kuis', 'tantangan')),
  score integer not null check (score >= 0),
  created_at timestamptz not null default now()
);

create index if not exists scores_game_score_idx
  on public.scores (game, score desc);

alter table public.profiles enable row level security;
alter table public.scores enable row level security;

-- Profil & skor boleh dibaca publik (untuk leaderboard).
create policy "profiles readable by everyone"
  on public.profiles for select using (true);
create policy "scores readable by everyone"
  on public.scores for select using (true);

-- Pengguna hanya boleh membuat/mengubah profil dan skor miliknya sendiri.
create policy "users insert own profile"
  on public.profiles for insert with check (auth.uid() = id);
create policy "users update own profile"
  on public.profiles for update using (auth.uid() = id);
create policy "users insert own scores"
  on public.scores for insert with check (auth.uid() = user_id);

-- Leaderboard: skor terbaik tiap pengguna per permainan.
create or replace view public.leaderboard as
select
  p.username,
  p.avatar,
  p.xp,
  p.level,
  p.title,
  s.game,
  max(s.score) as best_score,
  count(*) as sessions
from public.scores s
join public.profiles p on p.id = s.user_id
group by p.username, p.avatar, p.xp, p.level, p.title, s.game;

-- Izin akses API: baca publik, tulis hanya pengguna masuk (dibatasi RLS di atas).
grant select on public.profiles, public.scores, public.leaderboard to anon, authenticated;
grant insert, update on public.profiles to authenticated;
grant insert on public.scores to authenticated;
grant usage, select on sequence public.scores_id_seq to authenticated;
