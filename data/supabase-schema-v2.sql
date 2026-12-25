-- Nusantara Quest — penguatan server v2 (jalankan setelah supabase-schema.sql)
-- Supabase Dashboard > SQL Editor > New query > tempel > Run. Aman dijalankan ulang.

-- 1) Batas skor wajar per permainan.
alter table public.scores drop constraint if exists scores_score_range;
alter table public.scores add constraint scores_score_range check (
  (game = 'kuis' and score between 0 and 1090) or
  (game = 'tantangan' and score between 0 and 850)
);

-- 2) Idempotensi antrean offline: client_id unik per pengguna.
alter table public.scores add column if not exists client_id text;
create unique index if not exists scores_user_client_uidx
  on public.scores (user_id, client_id) where client_id is not null;

-- 3) XP/level/gelar tidak bisa diubah sembarang: XP hanya boleh naik
--    paling banyak 2000 per pembaruan dan tidak boleh turun dari klien.
create or replace function public.guard_profile_update()
returns trigger language plpgsql as $$
begin
  if new.xp < old.xp then
    raise exception 'XP tidak boleh turun';
  end if;
  if new.xp > old.xp + 2000 then
    raise exception 'Kenaikan XP terlalu besar';
  end if;
  -- Cooldown avatar 7 hari ditegakkan server.
  if new.avatar is distinct from old.avatar
     and old.avatar_changed_at is not null
     and old.avatar_changed_at > now() - interval '7 days' then
    raise exception 'Avatar baru bisa diganti 7 hari sekali';
  end if;
  if new.avatar is distinct from old.avatar then
    new.avatar_changed_at := now();
  end if;
  -- Cooldown nama pengguna 30 hari ditegakkan server.
  if new.username is distinct from old.username
     and old.username_changed_at is not null
     and old.username_changed_at > now() - interval '30 days' then
    raise exception 'Nama pengguna baru bisa diganti 30 hari sekali';
  end if;
  if new.username is distinct from old.username then
    new.username_changed_at := now();
  end if;
  return new;
end $$;

drop trigger if exists profiles_guard on public.profiles;
create trigger profiles_guard
  before update on public.profiles
  for each row execute function public.guard_profile_update();

-- 4) Progres antarperangkat: provinsi terjelajah & misi ikut tersimpan.
alter table public.profiles add column if not exists discovered jsonb not null default '[]'::jsonb;
alter table public.profiles add column if not exists missions jsonb not null default '[]'::jsonb;
alter table public.profiles add column if not exists badges jsonb not null default '[]'::jsonb;
