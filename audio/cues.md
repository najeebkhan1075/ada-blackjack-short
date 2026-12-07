# Sultana Steamboat - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,077,072 samples = 64.106 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.8 LU, max momentary -8.5 LUFS, max short-term -11.8 LUFS
- Stems: voice -13.8 LUFS, music -24.4 LUFS, sfx -31.8 LUFS (voice gain +6.52 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 5.04 dB, active (>0.1 dB) on 16.00 % of samples, >0.5 dB on 6.96 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.8 LU
    Threshold: -34.1 LUFS
    LRA low:   -15.6 LUFS
    LRA high:  -12.8 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-3.27 | -11.4 | -20.9 | -43.4 | -20.9 | 9.5 | 8.6 | 5.8 |
| setting | 3.27-11.83 | -12.8 | -23.4 | -31.0 | -23.8 | 11.0 | 11.6 | 4.8 |
| action | 11.83-21.41 | -13.9 | -23.9 | -38.1 | -23.8 | 9.9 | 11.4 | 5.6 |
| burst (dropout) | 21.41-28.18 | -13.8 | -26.8 | -27.9 | -26.8 | 13.0 | 14.4 | 6.7 |
| return | 28.18-37.25 | -13.7 | -25.7 | -31.4 | -24.9 | 11.2 | 10.4 | 6.4 |
| bowl | 37.25-40.61 | -13.6 | -25.1 | -29.2 | -24.0 | 10.4 | 9.5 | 5.1 |
| consequence | 40.61-49.89 | -14.9 | -25.4 | -43.0 | -25.3 | 10.4 | 9.4 | 5.4 |
| callback | 49.89-64.11 | -14.7 | -25.7 | -41.0 | -25.8 | 11.1 | 14.0 | 6.5 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.6, setting -8.4, action -8.4, return -8.5, bowl -8.8, consequence -9.7, callback -10.3, dropout -8.4.

Rides (music only, dB): 5.90-6.50 s -3.0, 23.70-24.30 s -4.0, 58.20-59.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.8 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | forest town air: breeze, river, distant birds (hook-setting) | -29 | -29.0 | -42.8 | +0.00 |
| 2 | 3.265 | 98.0 | family_murmur | dock crowd murmur | -10 | -16.0 | -30.0 | +0.00 |
| 3 | 15.306 | 459.2 | warning_clank | waiting ship: metal clank on dock | -7 | -13.0 | -26.8 | +0.00 |
| 4 | 21.414 | 642.4 | amb_blast (bed, integrated) | typhoon wind and sea rumble bed | -18 | -18.0 | -31.8 | +0.00 |
| 5 | 21.414 | 642.4 | fall_whistle | great wave whoosh | -6 | -12.0 | -25.8 | +0.00 |
| 6 | 25.358 | 760.7 | exploded_hit | aircraft swept, metal clank | -6 | -12.0 | -25.8 | +0.00 |
| 7 | 25.358 | 760.7 | impact_boom | capsize wave, then quiet | -12 | -18.0 | -31.8 | +0.00 |
| 8 | 25.358 | 760.7 | release_clank | capsizing wave crash | -10 | -16.0 | -29.8 | +0.00 |
| 9 | 26.858 | 805.7 | house_wreck | carrier deck wave | -5 | -11.0 | -24.8 | +0.00 |
| 10 | 28.178 | 845.3 | amb_farm2 (bed, integrated) | quiet river returns (deadpan-analogy-callback) | -30 | -30.0 | -43.8 | +0.00 |
| 11 | 28.178 | 845.3 | chickens_gone | hushed dock murmur | -13 | -19.0 | -33.1 | +0.00 |
| 12 | 30.390 | 911.7 | doors_smash | seawater pumped into tanks | -5 | -11.0 | -24.8 | +0.00 |
| 13 | 33.608 | 1008.2 | cat_bell | bathtub bottle clink | -16 | -22.0 | -35.8 | +0.20 |
| 14 | 33.608 | 1008.2 | hands_strain | wind strain whoosh | -10 | -16.0 | -29.8 | +0.00 |
| 15 | 33.608 | 1008.2 | squeeze_creak | hull timbers creak | -9 | -15.0 | -28.8 | +0.00 |
| 16 | 37.248 | 1117.4 | empty_swell | bathtub water swell | -10 | -16.0 | -29.8 | +0.00 |
| 17 | 38.248 | 1147.4 | empty_pop | bottle settling soft pop | -5 | -11.0 | -24.8 | +0.00 |
| 18 | 40.606 | 1218.2 | survived_clank | memorial quiet clanks | -11 | -17.0 | -30.8 | +0.00 |
| 19 | 49.886 | 1496.6 | crater_steps | footsteps by memorial | -16 | -22.0 | -35.8 | +0.00 |
| 20 | 50.686 | 1520.6 | theatre_step | quiet footstep 2/3 by the crater | -16 | -22.0 | -35.8 | +0.20 |
| 21 | 51.486 | 1544.6 | theatre_step | quiet footstep 3/3 by the crater | -16 | -22.0 | -35.8 | +0.00 |
| 22 | 63.206 | 1896.2 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.8 | +0.30 |
