# Modal plan — Ada Blackjack (Queue-2 #18)
- App: `ada-blackjack-short`; volume: `ada-blackjack-frames`.
- Repo: https://github.com/najeebkhan1075/ada-blackjack-short (public).
- Composition: `AdaShort`, 1808 frames, 60.254 s, 1440x2560 (scale 1.3333), 30 fps.
- Render: cpu=8, memory=16384, 37 chunks of 50 frames (last 1800-1807),
  per-frame JPEGs on volume, verified-skip resume, watchman (NO Modal schedule decorator).
- Template: london-beer-flood-short/modal via black-tom-short adaptation.
- Stitch: image2, -framerate 30 before -i, mux audio/mix.wav, no -shortest.
- Cost: ~$1.1-1.3 of $30/month free credit; $0 paid. Never pay.
- Do NOT start until SS Yongala Modal work is finished/clear (parent confirms).
