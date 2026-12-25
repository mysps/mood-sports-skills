# MOOD Sports Skills

Three Agent Skills for athletes help you score a recovery check-in, calculate even race splits for a run or swim, and compare pool lengths using swimming SWOLF scores. Each skill includes instructions for your assistant and a Python 3 calculator that uses only the standard library.

## Choose a skill

| Skill | Try asking | Worked result |
|---|---|---|
| [Recovery check-in](skills/recovery-check-in/) | “I picked the middle answer for each of the five recovery questions. What’s my score?” | Five answers of 3 out of 5 give 60%, rated **Train Smart**. |
| [Race pacing](skills/race-pacing/) | “What even splits do I need for a 52-minute 10K?” | Run **5:12/km** to reach 5 km in **26:00** and 10 km in **52:00**. |
| [Swim efficiency](skills/swim-efficiency/) | “I swam one 25 m length in 30 seconds with 18 strokes. What’s my SWOLF?” | Add 30 seconds and 18 strokes for **SWOLF 48**. Compare lengths using the same pool length, stroke style, and counting convention. |

## Install

From your project directory, run the command for the skill you want. Installation uses Node.js and npm. Your assistant needs Python 3 to run the calculator.

```sh
npx skills add mysps/mood-sports-skills --skill recovery-check-in
npx skills add mysps/mood-sports-skills --skill race-pacing
npx skills add mysps/mood-sports-skills --skill swim-efficiency
```

To install all three at once:

```sh
npx skills add mysps/mood-sports-skills --skill '*'
```

Browse the [four-language skills catalog](https://moodsports.app/skills) or [try the MOOD calculators](https://moodsports.app/tools). Star this repository to bookmark the skills, or [follow mysps](https://github.com/mysps) for updates.
