# NOTES — news-image-20261125

Entry: "The World in One Day — Wednesday, 25 November 2026"
Bounty: https://make.fun/bounty/news-image-20261125 ($100, 50 places, deadline 2026-11-27T00:00:00Z)

## Verified headlines used (all from Wednesday 25 November 2026)

All headlines below were verified against live sources on 27 Nov 2026 (03:55 WIB)
via browser search (news vertical). No headline was invented.

### Lead story — TRADE
- Headline: "US unveils new tariffs on 14 major economies"
- Sources: Reuters via BusinessWorld Online (25 Nov 2026, 17:48):
  "Trump administration set to unveil new tariffs after probe on excess
  factory capacity, sources say"; Daily Summary of World, 25 Nov 2026:
  "The US proposed new tariffs on 14 major economies".

### CONFLICT — Riyadh
- Headline: "Houthis hit Riyadh's tallest tower — 11 wounded"
- Sources: Reuters (25 Nov 2026): "Houthis hit Riyadh's tallest tower,
  11 wounded, Saudi Civil defense says"; WebIndia123 (25 Nov 2026):
  "India condemns Houthi attack on Riyadh tower that injured 11,
  including 2 Indians: MEA". Daily Summary of World (25 Nov, 16:59 UTC):
  "Houthis claim attack on Saudi Arabia's largest oil refinery".

### SPACE — China
- Headline: "China's Shenzhou-24 docks with first foreign astronaut"
- Sources: Reuters (25 Nov 2026, 17:47): "China's Shenzhou-24 docks at
  space station with Pakistani national as first foreign astronaut";
  10 Things Global News, 25 Nov 2026: "China Launches First Joint
  International Spaceflight" — Pakistani astronaut Muhammad Zeeshan Ali,
  first foreign crew member aboard China's Tiangong station.

### JUSTICE — Huawei
- Headline: "Huawei convicted in US trial over Iran business"
- Sources: Reuters (25 Nov 2026, 10:58): "China's Huawei convicted in
  sprawling US criminal trial over Iran business"; 10 Things Global News,
  25 Nov 2026: "Huawei Convicted in Landmark US Criminal Trial".

### ECONOMY — Bangladesh
- Headline: "Bangladesh raises garment wages 36% after protests"
- Sources: Reuters via BusinessWorld Online (25 Nov 2026, 17:47):
  "Bangladesh raises garment workers' minimum wage 36% after protests";
  Daily Summary of World, 25 Nov 2026: "Bangladesh raised the minimum
  monthly wage for entry-level garment workers to 17,000 takas, a 36
  percent increase, following weeks of violent protests."

### TRAGEDY — Cairo
- Headline: "At least 30 killed in Cairo fuel tanker fire"
- Sources: Daily Summary of World (25 Nov 2026, 18:55 UTC): "At least 30
  killed in fuel vehicle fire on Cairo ring road" — a vehicle carrying
  petroleum products overturned and caught fire in Imbaba district near
  Cairo; Standard Topic (25 Nov 2026): "Egyptian authorities arrest
  motorist after fuel truck fire kills 31".

### ALSO TODAY (footer box)
- "Poland to create no-fly zone near Ukraine border after incursions"
  (Daily Summary of World, 25 Nov 2026, 19:22 UTC).
- "Israeli judges recommend dropping key Netanyahu bribery case"
  (Daily Summary of World, 25 Nov 2026, 19:28 UTC).
- "Sinner out after knee surgery" (Reuters, 25 Nov 2026, 18:52:
  "Sinner set for extended spell on sidelines after knee surgery").

## Build
- `build_image.py` (authored in session) composes the 1024x1024 front page
  with PIL from real Noto Sans font files, so all headlines are exactly as
  written. Lead photo is an AI-generated container-port-at-dusk image
  (`assets/media-generation-cargo-port-dusk-*.webp`), used only as the
  lead illustration for the tariffs story.
- Output: `entry.png` (JPEG bytes, 1024x1024, under 1 MiB).
- `main.py` (Python 3.13, stdlib only, no network) copies `entry.png`
  byte-for-byte to `/output/entry.png`, so two runs are byte-identical.
