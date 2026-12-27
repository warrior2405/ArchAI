# ArchAI handoff (27 Dec 2026)

My setup: Windows, PowerShell, Python 3.13, i5-12500H, no GPU.

## Where things are
- Repo: https://github.com/warrior2405/ArchAI (public, deployed on Render)
- Live link: (add here)
- Local: D:\ArchAI\ArchAI-clean (run `git pull --no-rebase --no-edit` first)
- Code: archai_slab_beam_port/backend
- Main idea: ArchAI_All_Documents.md (107 questions, 30 conflict rules, layout tables)
- Test: python -m pytest tests/test_boq.py tests/test_demo_api.py -q  (16 pass)

## On GitHub already
Web demo, parking/garden/room questions, rule-scored layout options, redesigned page.

## Newest update (copy in and push)
demo.html, demo_api.py, questions.js (backend), conflicts.py (app/engine), test_demo_api.py (tests)

## What works
- Guided chat: 18 questions (English, Hindi, Gujarati)
- All 107 questions in an optional form, saved in the browser, downloadable as JSON
- 6 of 30 conflict rules: NUM_002, LOG_002, LOG_007, BUD_001, CAP_001, VAS_001
- Drawings, BOQ, layout options, room suggestions, budget warning

## Not done yet
- Most of the 107 answers do not change the drawings (the optional form is not linked to the chat)
- 24 conflict rules need inputs the engine does not use yet
- Road direction (Q21) is used only for one warning. Layout assumes road = north, but the site plan shows it south. Fix first: Vastu results are not reliable.
- Cost estimate uses the default layout, not the chosen option
- Setbacks, FSI 1.8, soil and seismic zone are fixed; floors fixed at two
- Interior (Track C), MEP (Track D), PDF report: not started
- Hindi/Gujarati for the first 5 questions were written by Claude: check them
- IS-code compliance is unverified; rates are illustrative

## Next tasks, in order
1. Fix road direction in layout and drawings
2. Link optional-form answers to the engine inputs
3. Add conflict rules as their inputs are added
4. Update README, then the resume entry

## Other: nanoGPT (D:\nanoGPT-master)
Shakespeare models trained (val loss 1.71, 1.51). War and Peace data prepared. GPT-2 fine-tuning on standby.
