---
title: "Keto Macro Calculator 2026: Find Your Perfect Keto Macros"
hide_title: true
description: "Calculate your personal keto macros based on your body, goals, and activity level. Get your daily fat, protein, and carb targets instantly."
date: 2026-05-21
lastmod: 2027-01-01T23:45:49Z
layout: "page"
author: "Keto Living Guide Editorial Team"
author_slug: "editorial-team"
author_title: "Editorial team"
---
## Keto Macro Calculator

Enter your details to calculate your personalized keto macros, the exact grams of fat, protein, and carbs you need daily.

{{< keto-calculator >}}

**Before you use a 25 gram carb target:** If you take insulin or a sulfonylurea (such as glipizide or glyburide), talk to your prescriber first, because [doses usually need to be cut when carbs drop](https://pmc.ncbi.nlm.nih.gov/articles/PMC6592353/). SGLT2 drugs such as Jardiance and Farxiga have been linked to [ketoacidosis in people eating keto](https://pmc.ncbi.nlm.nih.gov/articles/PMC7443033/), and it can happen with [near-normal blood sugar](https://www.gov.uk/drug-safety-update/sglt2-inhibitors-updated-advice-on-the-risk-of-diabetic-ketoacidosis). Blood pressure medicine may need adjusting too.

*Adjust macros after 2 weeks based on your results. Consult a healthcare provider before starting any diet.*

## How this calculator works

The calculator runs in the browser and recalculates whenever an input changes. It works in five steps.

1. Weight in pounds is divided by 2.2046 to get kilograms, and height in inches is multiplied by 2.54 to get centimeters.
2. Basal metabolic rate (BMR) is estimated as 10 times kilograms, plus 6.25 times centimeters, minus 5 times age. Then 5 is added for males or 161 is subtracted for females.
3. BMR is multiplied by the activity factor and then by the goal factor. The result is rounded to the nearest 10 calories, with a minimum of 1,000.
4. Net carbs are set to 25 g, and protein is set to 0.8 times body weight in pounds, rounded to a whole gram.
5. Fat gets the remaining calories. The calories from protein and carbs (4 per gram each) are subtracted from the total, and the remainder is divided by 9 calories per gram of fat. The result is rounded and never drops below 0.

## What the inputs mean

- **Sex:** Selects the constant in the BMR formula (add 5 for male, subtract 161 for female).
- **Age:** In years. The starting value is 35.
- **Height:** In inches. The starting value is 68.
- **Weight:** In pounds. The starting value is 180. It feeds both the BMR and the protein target.
- **Activity:** A multiplier of 1.2 (sedentary), 1.375 (lightly active), 1.55 (moderately active) or 1.725 (very active). Moderately active is preselected.
- **Goal:** A multiplier of 0.8 for losing fat, 1 for maintaining, or 1.1 for gaining muscle. Maintain is preselected.

An empty or non-numeric field counts as 0, which produces meaningless output until a real value is entered.

## Assumptions and limits

- Carbs are always 25 g. They do not change with sex, size, activity or goal.
- Protein depends only on total body weight. It does not use lean mass or body fat, and it stays the same across all three goals, so the goal setting only changes the amount of fat.
- Goal adjustments are flat percentages of the maintenance estimate. The code does not model how quickly weight changes or how the body adapts over time.
- The BMR formula is an estimate for the average person. The code has no input for body composition, medical conditions, pregnancy, medications or training volume.
- Only US units are supported, and the code does not check for unrealistic values such as an age of 0.
- The "net carbs" figure is a fixed target. The tool does not subtract fiber or sugar alcohols from any food.
- If the calorie floor of 1,000 applies, protein and carbs are unchanged, so fat absorbs the whole difference and can reach 0 g.

## How to use the result

Treat the output as a starting estimate, not a prescription. Weigh or log your food for a few days with a tracking app or nutrition labels, and compare your totals with the three gram targets. Keep carbs at or under the net carb figure, and aim to hit protein without going far above it.

If the results do not match what you see on the scale, change one setting at a time, such as the activity level or the goal, and compare the new numbers. Re-enter your weight after significant changes, because the protein target and the calorie estimate both depend on it.

Share the figures with a doctor or registered dietitian if you have a health condition, take medication, or are considering a low-calorie target.
