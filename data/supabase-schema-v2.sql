-- Nusantara Quest — penguatan server v2 (audit v4.2)
-- Jalankan SETELAH supabase-schema.sql, di Supabase Dashboard >
-- SQL Editor > New query > tempel seluruh isi file ini > Run.
-- Aman dijalankan ulang (idempoten). Idealnya dijalankan sebelum banyak
-- pemain mendaftar; bila pembuatan constraint/index gagal karena sudah
-- ada baris lama yang melanggar (mis. skor di atas batas wajar atau dua
-- nama pengguna yang sama persis beda huruf besar/kecil), periksa dan
-- rapikan baris itu dulu, lalu jalankan lagi.
--
-- Isi penguatan:
-- 1) Skor dibatasi rentang wajar per permainan (kuis maks 1080 =
--    10x100 + bonus rentetan 8x10; tantangan maks 860 = 8x100 + 6x10).
-- 2) client_id unik per pengguna: antrean skor offline yang terkirim
--    ulang tidak menjadi sesi dobel.
-- 3) XP hanya boleh naik, maks +2000 per pembaruan (klien mengirim
--    bertahap 1000); level & gelar dihitung ulang server dari XP.
--    Profil baru selalu mulai XP 0. Cooldown avatar 7 hari dan nama
--    pengguna 30 hari ditegakkan server, cap waktunya tidak bisa
--    dimundurkan dari klien.
-- 4) Progres penjelajahan (provinsi terjelajah, misi, badge, tema
--    mingguan, marka buku) tersimpan di profil dan hanya boleh
--    bertambah (union), agar XP tidak terhitung ganda antarperangkat.
-- 5) Nama pengguna unik tanpa membedakan huruf besar/kecil, format
--    nama/avatar divalidasi, dan izin API dibatasi per kolom.

-- ---------------------------------------------------------------------
-- 0) Samakan default & migrasi nilai lama sebelum constraint dipasang.
-- ---------------------------------------------------------------------
alter table public.profiles alter column avatar set default 'char-raka';
alter table public.profiles alter column title set default 'Pelayar Pemula';

update public.profiles
set avatar = 'char-sari'
where avatar like 'yoona-%' or avatar in ('cewek-1', 'cewek-2', 'cewek-3', 'cewek-4');
update public.profiles
set avatar = 'char-raka'
where avatar in ('cowok-1', 'cowok-2', 'cowok-3', 'cowok-4');
update public.profiles
set title = 'Pelayar Pemula'
where title = 'Penjelajah Pemula';

-- ---------------------------------------------------------------------
-- 1) Kolom progres antarperangkat + client_id antrean skor.
-- ---------------------------------------------------------------------
alter table public.profiles add column if not exists discovered jsonb not null default '[]'::jsonb;
alter table public.profiles add column if not exists missions   jsonb not null default '[]'::jsonb;
alter table public.profiles add column if not exists badges     jsonb not null default '[]'::jsonb;
alter table public.profiles add column if not exists progress   jsonb not null default '{}'::jsonb;
alter table public.scores   add column if not exists client_id  text;

-- ---------------------------------------------------------------------
-- 2) Constraint rentang & format.
-- ---------------------------------------------------------------------
alter table public.scores drop constraint if exists scores_score_range;
alter table public.scores add constraint scores_score_range check (
  (game = 'kuis'      and score between 0 and 1080) or
  (game = 'tantangan' and score between 0 and 860)
);

alter table public.scores drop constraint if exists scores_client_id_len;
alter table public.scores add constraint scores_client_id_len check (
  client_id is null or char_length(client_id) between 8 and 80
);

alter table public.profiles drop constraint if exists profiles_xp_nonneg;
alter table public.profiles add constraint profiles_xp_nonneg check (xp >= 0);

alter table public.profiles drop constraint if exists profiles_level_range;
alter table public.profiles add constraint profiles_level_range check (level between 1 and 10);

alter table public.profiles drop constraint if exists profiles_username_format;
alter table public.profiles add constraint profiles_username_format check (
  username = btrim(username)
  and username ~ '^[A-Za-z0-9 _.-]{3,20}$'
);

alter table public.profiles drop constraint if exists profiles_avatar_valid;
alter table public.profiles add constraint profiles_avatar_valid check (
  avatar in ('char-raka', 'char-bima', 'char-dimas', 'char-arka',
             'char-sari', 'char-laras', 'char-nadia', 'char-maya')
);

alter table public.profiles drop constraint if exists profiles_progress_types;
alter table public.profiles add constraint profiles_progress_types check (
  jsonb_typeof(discovered) = 'array'
  and jsonb_typeof(missions) = 'array'
  and jsonb_typeof(badges) = 'array'
  and jsonb_typeof(progress) = 'object'
);

-- ---------------------------------------------------------------------
-- 3) Index: nama unik case-insensitive, idempotensi skor, statistik.
-- ---------------------------------------------------------------------
create unique index if not exists profiles_username_lower_uidx
  on public.profiles (lower(username));
create unique index if not exists scores_user_client_uidx
  on public.scores (user_id, client_id) where client_id is not null;
create index if not exists scores_user_game_score_idx
  on public.scores (user_id, game, score desc);
create index if not exists scores_user_created_idx
  on public.scores (user_id, created_at desc);

-- ---------------------------------------------------------------------
-- 4) Validasi isi progres (daftar putih, tanpa duplikat, ukuran wajar).
-- ---------------------------------------------------------------------
create or replace function public.validate_progress_array(
  p_value jsonb, p_allowed text[], p_label text
) returns void
language plpgsql
set search_path = public, pg_temp
as $$
begin
  if jsonb_typeof(p_value) <> 'array' then
    raise exception '% harus berupa array', p_label;
  end if;
  if jsonb_array_length(p_value) > cardinality(p_allowed) then
    raise exception '% melebihi jumlah maksimum', p_label;
  end if;
  if exists (
    select 1 from jsonb_array_elements(p_value) as e(value)
    where jsonb_typeof(e.value) <> 'string'
       or not ((e.value #>> '{}') = any (p_allowed))
  ) then
    raise exception '% berisi nilai tidak dikenal', p_label;
  end if;
  if (select count(*) from (select distinct e.value
        from jsonb_array_elements(p_value) as e(value)) d)
     <> jsonb_array_length(p_value) then
    raise exception '% berisi duplikat', p_label;
  end if;
end $$;

create or replace function public.validate_progress_object(p_value jsonb)
returns void
language plpgsql
set search_path = public, pg_temp
as $$
declare
  v_key text;
begin
  if jsonb_typeof(p_value) <> 'object' then
    raise exception 'progress harus berupa objek';
  end if;
  if pg_column_size(p_value) > 16384 then
    raise exception 'progress terlalu besar';
  end if;
  for v_key in select jsonb_object_keys(p_value) loop
    if v_key <> all (array['weeklyClaimed', 'badgeDates', 'capDates',
                            'dailyOpened', 'saved', 'quizBestCorrect',
                            'quizBestStreak', 'challengeBestCorrect']) then
      raise exception 'progress berisi kunci tidak dikenal: %', v_key;
    end if;
  end loop;

  if p_value ? 'weeklyClaimed' then
    if jsonb_typeof(p_value -> 'weeklyClaimed') <> 'array'
       or jsonb_array_length(p_value -> 'weeklyClaimed') > 520
       or exists (
         select 1 from jsonb_array_elements(p_value -> 'weeklyClaimed') as e(value)
         where jsonb_typeof(e.value) <> 'string'
            or (e.value #>> '{}') !~ '^\d{4}-\d{2}-\d{2}$'
       ) then
      raise exception 'weeklyClaimed tidak valid';
    end if;
  end if;

  if p_value ? 'saved' then
    perform public.validate_progress_array(
      p_value -> 'saved',
      array['11','12','13','14','15','16','17','18','19','21',
            '31','32','33','34','35','36','51','52','53','61',
            '62','63','64','65','71','72','73','74','75','76',
            '81','82','91','92','93','94','95','96'],
      'saved');
  end if;

  if p_value ? 'badgeDates' then
    if jsonb_typeof(p_value -> 'badgeDates') <> 'object' then
      raise exception 'badgeDates harus berupa objek';
    end if;
  end if;
  if p_value ? 'capDates' then
    if jsonb_typeof(p_value -> 'capDates') <> 'object' then
      raise exception 'capDates harus berupa objek';
    end if;
  end if;
  if p_value ? 'dailyOpened' then
    if jsonb_typeof(p_value -> 'dailyOpened') <> 'boolean' then
      raise exception 'dailyOpened harus boolean';
    end if;
  end if;
  if p_value ? 'quizBestCorrect' then
    if jsonb_typeof(p_value -> 'quizBestCorrect') <> 'number' then
      raise exception 'quizBestCorrect harus angka';
    elsif (p_value ->> 'quizBestCorrect')::numeric not between 0 and 10 then
      raise exception 'quizBestCorrect di luar rentang 0-10';
    end if;
  end if;
  if p_value ? 'quizBestStreak' then
    if jsonb_typeof(p_value -> 'quizBestStreak') <> 'number' then
      raise exception 'quizBestStreak harus angka';
    elsif (p_value ->> 'quizBestStreak')::numeric not between 0 and 10 then
      raise exception 'quizBestStreak di luar rentang 0-10';
    end if;
  end if;
  if p_value ? 'challengeBestCorrect' then
    if jsonb_typeof(p_value -> 'challengeBestCorrect') <> 'number' then
      raise exception 'challengeBestCorrect harus angka';
    elsif (p_value ->> 'challengeBestCorrect')::numeric not between 0 and 8 then
      raise exception 'challengeBestCorrect di luar rentang 0-8';
    end if;
  end if;
end $$;

-- ---------------------------------------------------------------------
-- 5) Penjaga profil: profil baru mulai dari nol; pembaruan dibatasi.
-- ---------------------------------------------------------------------
create or replace function public.guard_profile_insert()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
  new.xp := 0;
  new.level := 1;
  new.title := 'Pelayar Pemula';
  new.discovered := '[]'::jsonb;
  new.missions := '[]'::jsonb;
  new.badges := '[]'::jsonb;
  new.progress := '{}'::jsonb;
  new.avatar_changed_at := now();
  new.username_changed_at := now();
  new.created_at := now();
  return new;
end $$;

create or replace function public.guard_profile_update()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
  new.id := old.id;
  new.created_at := old.created_at;

  if new.xp < old.xp then
    raise exception 'XP tidak boleh turun';
  end if;
  if new.xp > old.xp + 2000 then
    raise exception 'Kenaikan XP terlalu besar dalam satu pembaruan';
  end if;
  -- Level & gelar selalu dihitung server dari XP (400 XP per level).
  new.level := least(10, new.xp / 400 + 1);
  new.title := case
    when new.level <= 2 then 'Pelayar Pemula'
    when new.level <= 4 then 'Penjelajah Pulau'
    when new.level <= 6 then 'Kartografer Muda'
    when new.level <= 8 then 'Nakhoda Nusantara'
    else 'Master Atlas'
  end;

  -- Cooldown avatar 7 hari; cap waktu tidak bisa dimundurkan klien.
  if new.avatar is distinct from old.avatar then
    if old.avatar_changed_at is not null
       and old.avatar_changed_at > now() - interval '7 days' then
      raise exception 'Avatar baru bisa diganti 7 hari sekali';
    end if;
    new.avatar_changed_at := now();
  else
    new.avatar_changed_at := old.avatar_changed_at;
  end if;

  -- Cooldown nama pengguna 30 hari; cap waktu tidak bisa dimundurkan.
  if new.username is distinct from old.username then
    if old.username_changed_at is not null
       and old.username_changed_at > now() - interval '30 days' then
      raise exception 'Nama pengguna baru bisa diganti 30 hari sekali';
    end if;
    new.username_changed_at := now();
  else
    new.username_changed_at := old.username_changed_at;
  end if;

  perform public.validate_progress_array(
    new.discovered,
    array['11','12','13','14','15','16','17','18','19','21',
          '31','32','33','34','35','36','51','52','53','61',
          '62','63','64','65','71','72','73','74','75','76',
          '81','82','91','92','93','94','95','96'],
    'discovered');
  perform public.validate_progress_array(
    new.missions,
    array['m01','m02','m03','m04','m05','m06','m07',
          'm08','m09','m10','m11','m12','m13','m14'],
    'missions');
  perform public.validate_progress_array(
    new.badges,
    array['jelajah-1','jelajah-10','jelajah-20','jelajah-38',
          'misi-1','misi-7','misi-14','kuis-1','kuis-8','kuis-10',
          'kuis-streak-5','banding-1','banding-8','mingguan-1',
          'marka-1','marka-5','marka-10','harian-1'],
    'badges');
  perform public.validate_progress_object(new.progress);

  -- Progres hanya boleh bertambah (union antarperangkat), tidak berkurang.
  if not (new.discovered @> old.discovered) then
    raise exception 'Provinsi terjelajah tidak boleh berkurang';
  end if;
  if not (new.missions @> old.missions) then
    raise exception 'Misi selesai tidak boleh berkurang';
  end if;
  if not (new.badges @> old.badges) then
    raise exception 'Badge tidak boleh berkurang';
  end if;
  if not (coalesce(new.progress -> 'weeklyClaimed', '[]'::jsonb)
          @> coalesce(old.progress -> 'weeklyClaimed', '[]'::jsonb)) then
    raise exception 'Target mingguan tuntas tidak boleh berkurang';
  end if;

  return new;
end $$;

drop trigger if exists profiles_guard_insert on public.profiles;
create trigger profiles_guard_insert
  before insert on public.profiles
  for each row execute function public.guard_profile_insert();

drop trigger if exists profiles_guard on public.profiles;
create trigger profiles_guard
  before update on public.profiles
  for each row execute function public.guard_profile_update();

-- ---------------------------------------------------------------------
-- 6) Penjaga skor: cap waktu server + batas laju sesi per jam.
-- ---------------------------------------------------------------------
create or replace function public.guard_score_insert()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
  new.created_at := now();
  if (select count(*) from public.scores
      where user_id = new.user_id
        and created_at > now() - interval '1 hour') >= 60 then
    raise exception 'Terlalu banyak skor dalam satu jam. Coba lagi nanti ya.';
  end if;
  return new;
end $$;

drop trigger if exists scores_guard_insert on public.scores;
create trigger scores_guard_insert
  before insert on public.scores
  for each row execute function public.guard_score_insert();

-- ---------------------------------------------------------------------
-- 7) Leaderboard view (dikelompokkan per pengguna, bukan per nama).
-- ---------------------------------------------------------------------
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
group by p.id, p.username, p.avatar, p.xp, p.level, p.title, s.game;

-- ---------------------------------------------------------------------
-- 8) RLS eksplisit + izin API per kolom.
-- ---------------------------------------------------------------------
alter table public.profiles enable row level security;
alter table public.scores enable row level security;

drop policy if exists "profiles readable by everyone" on public.profiles;
create policy "profiles readable by everyone"
  on public.profiles for select using (true);
drop policy if exists "scores readable by everyone" on public.scores;
create policy "scores readable by everyone"
  on public.scores for select using (true);
drop policy if exists "users insert own profile" on public.profiles;
create policy "users insert own profile"
  on public.profiles for insert with check (auth.uid() = id);
drop policy if exists "users update own profile" on public.profiles;
create policy "users update own profile"
  on public.profiles for update
  using (auth.uid() = id) with check (auth.uid() = id);
drop policy if exists "users insert own scores" on public.scores;
create policy "users insert own scores"
  on public.scores for insert with check (auth.uid() = user_id);

revoke insert, update on public.profiles from authenticated;
revoke insert on public.scores from authenticated;
grant select on public.profiles, public.scores, public.leaderboard
  to anon, authenticated;
grant insert (id, username, avatar, xp, level, title,
              avatar_changed_at, username_changed_at,
              discovered, missions, badges, progress)
  on public.profiles to authenticated;
grant update (username, avatar, xp, level, title,
              avatar_changed_at, username_changed_at,
              discovered, missions, badges, progress)
  on public.profiles to authenticated;
grant insert (user_id, game, score, client_id)
  on public.scores to authenticated;
grant usage, select on sequence public.scores_id_seq to authenticated;

-- Selesai. Pemeriksaan cepat (opsional, jalankan terpisah):
-- select column_name from information_schema.columns
--   where table_schema = 'public' and table_name = 'profiles'
--   order by ordinal_position;
-- select tgname from pg_trigger
--   where tgrelid in ('public.profiles'::regclass, 'public.scores'::regclass)
--     and not tgisinternal;

-- 5) Hilangkan peringatan Security Definer View: leaderboard memakai
--    izin penanya (security_invoker). Data leaderboard memang publik
--    (select dibuka untuk anon/authenticated), jadi tidak ada yang bocor.
alter view public.leaderboard set (security_invoker = true);
