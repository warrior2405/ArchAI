# Handoff (27 Dec 2026)

My setup: Windows, PowerShell, Python 3.13, i5-12500H, no GPU.

## ArchAI
- Repo: https://github.com/warrior2405/ArchAI
- Local folder to use: D:\ArchAI\ArchAI-clean (run `git pull` first)
- Working code: archai_slab_beam_port/backend (demo_api.py, demo.html, app/engine/)
- Done: web demo, "no estimate when rooms don't fit" fix, 10 tests passing locally, README, old folders removed (backup tag: before-cleanup), GitHub Actions workflow
- Deployed on Render (free)
- Live link: (add here)

### Still to check
- Live site: default house and a 6 x 6 m plot
- Actions badge shows "passing"
- Add the live link to the README
- Finalise the resume entry

### Possible next feature
Plain-English input ("3 bedroom house on 18 x 12 m plot") using an already trained model. No training needed.

## nanoGPT (D:\nanoGPT-master)
- Shakespeare models trained: val loss 1.71 (small), 1.51 (medium)
- War and Peace data prepared; training result not yet shared
- Optional: War and Peace + Monte Cristo (data\bigbooks)
- Step 5 (fine-tune GPT-2): on standby
