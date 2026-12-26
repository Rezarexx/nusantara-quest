-- Nusantara Quest — penguatan server v3 (anti-cheat leaderboard, v5.12)
-- Jalankan SETELAH supabase-schema.sql dan supabase-schema-v2.sql, di
-- Supabase Dashboard > SQL Editor > New query > tempel seluruh isi
-- file ini > Run. Aman dijalankan ulang (idempoten).
--
-- PENTING sebelum menjalankan:
-- * Website v5.12 (atau lebih baru) harus sudah live lebih dulu.
--   Klien lama yang masih terbuka di tab pemain tidak mengirim bukti
--   sesi, jadi skor barunya akan ditolak dengan pesan meminta main
--   lagi — memuat ulang halaman memperbaikinya.
-- * Skor antrean offline lama (sebelum v5.12, tanpa bukti sesi) juga
--   akan ditolak dan dibuang klien. Jalankan saat lalu lintas sepi.
--
-- Isi penguatan:
-- 1) Setiap skor baru wajib membawa bukti sesi permainan
--    (session_proof): urutan jawaban, benar/salah, poin dasar, dan
--    waktu tiap jawaban. Trigger memvalidasi jumlah jawaban, poin
--    yang sah per permainan, jeda antarjawaban, durasi total wajar,
--    lalu menghitung ulang skor + rentetan dari bukti itu. Skor yang
--    tidak cocok dengan buktinya ditolak.
-- 2) client_id wajib ada (idempotensi antrean offline).
-- 3) Batas laju skor diperketat: maks 40 sesi per jam per pengguna
--    (sebelumnya 60).
-- 4) XP: kenaikan per pembaruan diperketat ke +1000 (sesuai langkah
--    klien) dan total kenaikan dibatasi +15000 per jendela 1 jam,
--    dicatat trigger di kolom yang tidak bisa ditulis klien.
--
-- Sisa celah yang JUJUR masih ada (bukan anti-cheat mutlak):
-- pemilik akun yang memalsukan bukti sesi lengkap lewat API (urutan
-- jawaban + waktu yang masuk akal) masih bisa lolos, karena jawaban
-- benar dihitung di klien. Penutupan total butuh logika permainan di
-- server (Edge Function yang mengacak soal dan menilai jawaban).
-- Bukti bertanda legacy (penautan skor terbaik lama perangkat, satu
-- kali per akun dari klien) juga diterima apa adanya agar fitur
-- penautan progres tidak rusak.

-- ---------------------------------------------------------------------
-- 1) Kolom bukti sesi + jendela laju XP.
-- ---------------------------------------------------------------------
alter table public.scores   add column if not exists session_proof   jsonb;
alter table public.profiles add column if not exists xp_window_start timestamptz;
alter table public.profiles add column if not exists xp_window_gain  integer not null default 0;

-- ---------------------------------------------------------------------
-- 2) Validasi bukti sesi permainan.
--    Format bukti klien v5.12:
--    {"v":1,"kind":"quiz"|"challenge","id":"...","dur":ms,
--     "fin":epoch_ms,"ans":[[benar01,poin_dasar,elapsed_ms],...],
--     "score":n,"correct":n,"streak":n}
--    atau penautan lama: {"v":1,"legacy":1,"kind":...,"score":n}
-- ---------------------------------------------------------------------
create or replace function public.validate_score_proof(
  p_game text, p_score integer, p_proof jsonb
) returns void
language plpgsql
set search_path = public, pg_temp
as $$
declare
  v_kind text;
  v_expected_answers integer;
  v_min_dur integer;
  v_dur numeric;
  v_fin numeric;
  v_ans jsonb;
  v_entry jsonb;
  v_c integer;
  v_pts integer;
  v_t numeric;
  v_prev_t numeric := 0;
  v_total integer := 0;
  v_correct integer := 0;
  v_streak integer := 0;
  v_best integer := 0;
  v_i integer := 0;
begin
  if p_proof is null or jsonb_typeof(p_proof) <> 'object' then
    raise exception 'Bukti sesi permainan wajib ada. Muat ulang halaman lalu main lagi ya.';
  end if;
  if coalesce((p_proof ->> 'v')::integer, 0) <> 1 then
    raise exception 'Bukti sesi permainan tidak dikenal. Muat ulang halaman lalu main lagi ya.';
  end if;
  v_kind := p_proof ->> 'kind';
  if (p_game = 'kuis' and v_kind <> 'quiz')
     or (p_game = 'tantangan' and v_kind <> 'challenge') then
    raise exception 'Bukti sesi tidak cocok dengan permainannya.';
  end if;
  if coalesce((p_proof ->> 'score')::integer, -1) <> p_score then
    raise exception 'Bukti sesi tidak cocok dengan skornya.';
  end if;

  -- Penautan skor terbaik lama perangkat (satu kali per akun).
  if coalesce((p_proof ->> 'legacy')::integer, 0) = 1 then
    return;
  end if;

  v_expected_answers := case when p_game = 'kuis' then 10 else 8 end;
  v_min_dur := case when p_game = 'kuis' then 4000 else 3200 end;
  v_dur := (p_proof ->> 'dur')::numeric;
  v_fin := (p_proof ->> 'fin')::numeric;
  if v_dur is null or v_dur < v_min_dur or v_dur > 21600000 then
    raise exception 'Bukti sesi: durasi permainan tidak wajar.';
  end if;
  if v_fin is null
     or v_fin > extract(epoch from now()) * 1000 + 300000
     or v_fin < extract(epoch from now()) * 1000 - 7776000000 then
    raise exception 'Bukti sesi: waktu selesai tidak wajar.';
  end if;

  v_ans := p_proof -> 'ans';
  if v_ans is null or jsonb_typeof(v_ans) <> 'array'
     or jsonb_array_length(v_ans) <> v_expected_answers then
    raise exception 'Bukti sesi: jumlah jawaban tidak lengkap.';
  end if;

  for v_entry in select value from jsonb_array_elements(v_ans) loop
    v_i := v_i + 1;
    if jsonb_typeof(v_entry) <> 'array' or jsonb_array_length(v_entry) <> 3 then
      raise exception 'Bukti sesi: format jawaban tidak valid.';
    end if;
    v_c := (v_entry ->> 0)::integer;
    v_pts := (v_entry ->> 1)::integer;
    v_t := (v_entry ->> 2)::numeric;
    if v_c not in (0, 1) then
      raise exception 'Bukti sesi: format jawaban tidak valid.';
    end if;
    if v_c = 1 and not (
      (p_game = 'kuis' and v_pts in (30, 60, 100))
      or (p_game = 'tantangan' and v_pts = 100)
    ) then
      raise exception 'Bukti sesi: poin jawaban tidak sah.';
    end if;
    if v_c = 0 and v_pts <> 0 then
      raise exception 'Bukti sesi: poin jawaban tidak sah.';
    end if;
    if v_t is null or v_t > v_dur
       or (v_i = 1 and v_t < 200)
       or (v_i > 1 and v_t < v_prev_t + 120) then
      raise exception 'Bukti sesi: urutan waktu jawaban tidak wajar.';
    end if;
    v_prev_t := v_t;
    if v_c = 1 then
      v_correct := v_correct + 1;
      v_streak := v_streak + 1;
      v_best := greatest(v_best, v_streak);
      v_total := v_total + v_pts + case when v_streak >= 3 then 10 else 0 end;
    else
      v_streak := 0;
    end if;
  end loop;

  if v_total <> p_score
     or coalesce((p_proof ->> 'correct')::integer, -1) <> v_correct
     or coalesce((p_proof ->> 'streak')::integer, -1) <> v_best then
    raise exception 'Bukti sesi tidak cocok dengan skornya.';
  end if;
end $$;

-- ---------------------------------------------------------------------
-- 3) Penjaga skor: bukti wajib + client_id wajib + batas laju 40/jam.
-- ---------------------------------------------------------------------
create or replace function public.guard_score_insert()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
begin
  new.created_at := now();
  if new.client_id is null or char_length(new.client_id) < 8 then
    raise exception 'Bukti sesi permainan wajib ada. Muat ulang halaman lalu main lagi ya.';
  end if;
  perform public.validate_score_proof(new.game, new.score, new.session_proof);
  if (select count(*) from public.scores
      where user_id = new.user_id
        and created_at > now() - interval '1 hour') >= 40 then
    raise exception 'Terlalu banyak skor dalam satu jam. Coba lagi nanti ya.';
  end if;
  return new;
end $$;

drop trigger if exists scores_guard_insert on public.scores;
create trigger scores_guard_insert
  before insert on public.scores
  for each row execute function public.guard_score_insert();

-- ---------------------------------------------------------------------
-- 4) Penjaga profil: sama seperti v2, ditambah batas XP +1000 per
--    pembaruan dan +15000 per jendela 1 jam (kolom jendela hanya
--    ditulis trigger, tidak diberi izin tulis ke klien).
-- ---------------------------------------------------------------------
create or replace function public.guard_profile_update()
returns trigger
language plpgsql
set search_path = public, pg_temp
as $$
declare
  v_gain integer;
begin
  new.id := old.id;
  new.created_at := old.created_at;

  if new.xp < old.xp then
    raise exception 'XP tidak boleh turun';
  end if;
  if new.xp > old.xp + 1000 then
    raise exception 'Kenaikan XP terlalu besar dalam satu pembaruan';
  end if;
  v_gain := new.xp - old.xp;
  if v_gain > 0 then
    if old.xp_window_start is null
       or old.xp_window_start < now() - interval '1 hour' then
      new.xp_window_start := now();
      new.xp_window_gain := v_gain;
    else
      new.xp_window_start := old.xp_window_start;
      new.xp_window_gain := coalesce(old.xp_window_gain, 0) + v_gain;
    end if;
    if new.xp_window_gain > 15000 then
      raise exception 'Batas XP per jam tercapai. XP sisanya tersinkron nanti ya.';
    end if;
  else
    new.xp_window_start := old.xp_window_start;
    new.xp_window_gain := old.xp_window_gain;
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

drop trigger if exists profiles_guard on public.profiles;
create trigger profiles_guard
  before update on public.profiles
  for each row execute function public.guard_profile_update();

-- ---------------------------------------------------------------------
-- 5) Izin API: klien boleh mengirim session_proof; kolom jendela XP
--    sengaja tidak diberi izin tulis.
-- ---------------------------------------------------------------------
grant insert (user_id, game, score, client_id, session_proof)
  on public.scores to authenticated;

-- Selesai. Pemeriksaan cepat (opsional, jalankan terpisah):
-- select column_name from information_schema.columns
--   where table_schema = 'public' and table_name = 'scores'
--   order by ordinal_position;
-- select public.validate_score_proof('kuis', 0,
--   '{"v":1,"kind":"quiz","id":"uji","dur":60000,"fin":0,
--     "ans":[[0,0,1000],[0,0,2000],[0,0,3000],[0,0,4000],[0,0,5000],
--            [0,0,6000],[0,0,7000],[0,0,8000],[0,0,9000],[0,0,10000]],
--     "score":0,"correct":0,"streak":0}'::jsonb);
-- (contoh di atas sengaja gagal di cek waktu selesai karena fin=0;
--  ganti fin dengan epoch ms sekarang untuk uji lolos.)
