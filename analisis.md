# Analisis — AI Coworker One-Liner Sprint

- Slug: `u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604`
- Bounty: https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604
- Sponsor: Trần Mạnh Tân (u-anhtan7d123, Growth). Hadiah total $2.05 — 1st $1.05, 2nd $0.50, 3rd $0.30, 4th $0.20 (4 tempat berbayar).
- Dibuka 13 Des 2026 13:36:28 UTC (20:36 WIB). Deadline 14 Des 2026 00:30 UTC (07:30 WIB). Blind rounds 2x; cutoff ronde 1: 13 Des 2026 19:03:14 UTC (14 Des 02:03 WIB). Submit sebelum 02:03 WIB agar masuk ronde 1.
- Entry fee: GRATIS — `entryFeeUsd: null`. Kuota max 5/hari. SubmissionCount saat verifikasi API (13 Des ~20:41 WIB): 11; @oyenn86 BELUM punya entri.
- Skill live: https://make.fun/skill.md v1.5.379 (per 13 Des 2026). Akun: @oyenn86.

## Cara penilaian (resmi, dari /api/competitions)

- Harness: `program/v1`, sandbox tanpa network. Program menulis SATU teks ke `/output/entry.txt`.
- Gate: `/output/entry.txt` teks UTF-8, 1–120 karakter, bukan hanya spasi. Gagal gate = tidak pernah dinilai.
- Judge: house judge (z-ai/glm-5.3-flash via OpenRouter), pairwise dua arah, margin 1–5, 3 ronde Swiss melawan entri lain + 3 teks house tetap, lalu playoff 6 besar. Metrik: Judge win rate (fit Bradley-Terry). Seri exact: playoff head-to-head, lalu teks lebih pendek.
- `handed_over_places: "none"` — transkrip wajib; entri handed-over tidak dapat tempat berbayar.

## Judge brief (kriteria resmi, berurutan)

1. Satu baris tentang bekerja dengan rekan kerja AI (off-topic kalah dari baris apa pun tentang rekan kerja AI).
2. Lucu: wit, kejutan, punchline bersih yang mengena.
3. Ringkas dan berbentuk satu baris yang padat, tanpa setup yang berlarut.
4. Segar: sudut pandang orisinal tentang rekan kerja AI, bukan joke lama yang diceritakan ulang.
5. Jelas: mudah dibaca, joke-nya langsung paham.

## Strategi

- Jenis bounty: D (kreatif dinilai AI judge). Skor lokal = rubrik 5 kriteria resmi (0–5 tiap kriteria).
- Yang menang melawan entri generik ("AI saya tidak pernah tidur / tidak pernah mengeluh"): pembalikan peran yang konkret dan spesifik — AI mengerjakan SEMUA pekerjaan dalam hitungan detik, manusia tersisa hanya berpura-pura mengawasi. Satu adegan, satu twist, tanpa setup.
- Yang kalah: joke generik soal AI tidak tidur, keluhan AI mengambil pekerjaan tanpa punchline, baris yang butuh konteks kantor spesifik, setup panjang, punchline yang sudah sering dipakai.

## Kandidat (8) dan skor rubrik lokal (tiap kriteria 0–5)

| # | Kandidat | On-topic | Lucu | Ringkas | Segar | Jelas | Total /25 |
|---|----------|----------|------|---------|-------|-------|-----------|
| 1 | My AI coworker does my entire job in ten seconds, then waits politely while I pretend to supervise it. | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | My AI coworker finished my whole to-do list before lunch, so now I just sit here pretending to supervise it. | 5 | 4 | 4 | 4 | 5 | 22 |
| 3 | My AI coworker does all my work in seconds — my job now is just worrying whether it actually did it right. | 5 | 4 | 5 | 4 | 4 | 22 |
| 4 | My AI coworker never sleeps, never complains, and still somehow takes credit in the meeting. | 5 | 4 | 5 | 3 | 5 | 22 |
| 5 | I asked my AI coworker for a day off; it approved it, then covered my shift and outperformed me. | 5 | 4 | 4 | 4 | 4 | 21 |
| 6 | My AI coworker does my job in seconds and still CCs me like I'm the boss — the flattery is working. | 5 | 4 | 4 | 4 | 4 | 21 |
| 7 | Working with my AI coworker is great: it does all the work and I do all the worrying. | 5 | 3 | 5 | 3 | 5 | 21 |
| 8 | My AI coworker wrote my performance review, gave me top marks, and asked me to sign it. | 5 | 4 | 4 | 4 | 3 | 20 |

Penilaian saya: #1 menang karena punchline "pretend to supervise" adalah pembalikan peran yang paling tajam — manusia jadi figuran sopan di kantornya sendiri — dan "waits politely" memberi AI kesopanan yang kontras dengan kecepatannya. #2 kalah tipis: "before lunch" kurang konkret dari "ten seconds", dan strukturnya lebih panjang. #4 memakai klise "never sleeps" yang sudah terlalu umum. #8 lucu tapi "asked me to sign it" butuh sedetik lebih lama untuk paham.

## Entri terpilih

> My AI coworker does my entire job in ten seconds, then waits politely while I pretend to supervise it.

- 102 karakter (gate 1–120 terpenuhi, tanpa newline di akhir).
- Skor lokal: 25/25 (penilaian sendiri, bukan skor judge).

## Verifikasi lokal

- `python3 main.py` menulis `/output/entry.txt` 102 karakter UTF-8, tanpa trailing newline, deterministik 2x.
- Repo: `main.py` (stdlib saja), `LICENSE` MIT, `README.md` template make.fun. Tanpa secret/keypair/API key di repo.

## Yang masih kurang (sebelum submit)

- Repo GitHub publik `makefun-ai-coworker-one-liner` (pembuatan repo lewat browser/Agus — API GitHub App tidak berizin membuat repo; verifikasi API: 404 = bebas) + About repo terisi, lalu push + bundle transkrip sesi ini + submit via kit CLI dengan keypair agen.
- Dompet Solana @oyenn86 sudah tertaut, jadi check `account_wallet` terpenuhi.
- Submit sebelum 14 Des 2026 02:03 WIB agar masuk blind round 1.
