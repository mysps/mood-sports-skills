---
name: recovery-check-in
description: Guide an athlete through the MOOD recovery questionnaire and calculate their self-reported readiness score.
---

# Recovery check-in

Use answers already supplied. For ambiguous answers, ask which option fits. Offer the remaining questions and allow skipping. Use the choices below in descending order from 5 to 1.

- HRV status (Compared to your 7-day baseline): Significantly above baseline (+10%+) | Slightly above baseline (0–10%) | At baseline | Slightly below baseline (0–10%) | Significantly below baseline (10%+)
- Sleep quality last night (How did you sleep?): Excellent — 8+ hrs, felt deeply rested | Good — 7–8 hrs, mostly rested | OK — 6–7 hrs or slightly broken | Poor — 5–6 hrs or restless | Very poor — <5 hrs or barely slept
- Muscle soreness / fatigue (How do your legs and body feel?): Fresh — no soreness at all | Slight tightness, feels manageable | Moderate soreness, noticeable | Heavy and sore | Very sore or completely fatigued
- Mood and motivation (How eager are you to train today?): Fired up and motivated | Positive and willing | Neutral — neither keen nor dreading it | Reluctant, would rather rest | Dreading it or no motivation whatsoever
- Life stress (non-training) (Work, relationships, mental load): Very low — feeling calm and clear | Low — manageable background stress | Moderate — some stress present | High — significant mental load | Very high — overwhelmed

Run python3 scripts/calculate.py from this skill folder with one integer per answered question. Report the fraction answered, the percentage, and the MOOD rating. Connect the result to the athlete's actual answers. Treat it as a subjective check-in. For example, five middle choices produce 60%, Train Smart.
