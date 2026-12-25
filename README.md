# MOOD Sports Skills

MOOD Sports Skills gives amateur and professional endurance athletes three calculators they can use in an AI assistant: a morning recovery check-in, a race pace calculator for running and swimming, and a swimming efficiency calculator that scores each pool length using SWOLF (seconds + strokes).

A runner preparing for a first 10K can turn a finish-time goal into kilometre splits. A competitive swimmer or triathlon coach can use a target swim time to set 100 m splits, then compare two lengths of the same stroke to see whether the difference came from time or stroke count. Before a session, an athlete can record how they slept, how sore they feel, and how their heart rate variability (HRV) compares with their usual baseline.

## How do I use a Strava activity with these skills?

Copy the distance and elapsed time from your Strava activity into your assistant. For example, ask “My Strava run was 10 km in 52 minutes. What would even splits look like over that distance?” The race pacing skill gives a reference pace of **5:12/km**. You can compare those targets with the splits you actually ran. The same workflow works with a watch summary or training diary. You choose the numbers to share, and the calculator runs locally without a Strava login.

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
