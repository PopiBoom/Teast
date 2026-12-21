# Character sheet prompt (Nano Banana 3)

## The sheet that works best (tested 19 Dec 2026, 16:9, 2k)

One picture, three zones. This layout gave a clean, same-face result on the first try for 4 characters.

```
Character reference sheet, one single 16:9 image, for a [hand-drawn 2D anime film].

STYLE: [line, fills, shadow, palette of 4 colours].

SUBJECT: [NAME], [who, age, build]. [Face]. [Hair]. [Costume, piece by piece]. [Props]. The same [person] in every panel.

BACKGROUND: seamless [ivory] paper with a very faint grid of small dots. No props.

LAYOUT, left to right, three zones separated by thin blue hairlines:
1. TURNAROUND: four full-body figures, same height, feet on one thin baseline. In order: FRONT, THREE-QUARTER, SIDE profile, BACK.
   [For a giant or a monster: one small plain grey human silhouette next to the SIDE view, for scale. No label on it.]
2. FACE: one large head-and-shoulders portrait that takes the full height of the sheet.
3. A narrow column on the far right. Top: one full-body action figure, [the signature move], labelled ATTACK.
   Middle: POWER, a bust in power mode: [glowing eyes, hair up, energy colour].
   Below: a row of small detail crops: [4 props or marks]. Bottom: five round colour swatches.

TYPOGRAPHY: top left, bold condensed capitals "[NAME]", with a small orange pill tag "CHARACTER [01]".
Small grey capital labels: FRONT, 3/4, SIDE, BACK, FACE, ATTACK, POWER, DETAILS. No other text. No colour codes. No numbers.

RULES: same face, same outfit, same build in every panel. Clean, sharp. No logos. No watermark.
```

Why ATTACK and POWER: the video model copies these poses. They give it the signature move and the power-up look.
To change a design and keep the character: send the old sheet as a reference picture and say "keep the exact design".

## Simple sheet (fallback: six numbered panels)

Fill the [brackets]. One sheet for each character. Wide picture (21:9 or 16:9), 2k.

```
Character reference sheet for an animated film. Not a scene. Flat, even light. Plain light grey background.
Style: [look, e.g. 90s cel anime, clean ink line, flat fills, one hard shadow tone].

One character only: [name], [age, build, height].
[Face: eye shape and size, brows, nose, mouth, skin]. Eyes narrow, of ordinary size.
[Hair: colour, length, how it moves].
[Costume: each piece, colour, material]. [Props: each one, where it is carried].
[One thing that makes the outline easy to read from far away].

Six numbered panels in one row, a small number in the top left corner of each panel:
1. Full body, front, neutral pose, looks at camera.
2. Full body, side.
3. Full body, back.
4. Face close-up, neutral.
5. Face close-up, [main feeling of the story, e.g. angry, teeth set].
6. Props laid flat: [list].

The same design in every panel. No text but the panel numbers. No logos. No other characters. No background objects.
```

## Place picture

```
Background plate for an animated film. No people. No text.
Style: [same look line as the sheets].
Place: [where], [time of day], [weather], [3 big shapes that make it easy to know], [light direction and colour].
Wide establishing view. Clear floor space in the middle for the action.
```

## Storyboard picture

Give the approved sheets as references.

```
Storyboard page for an animated scene. Rough pencil drawing, grey tone, not final art.
[N] numbered panels in reading order, same frame shape ([aspect]). A small number in the corner of each panel.
Characters look like the reference sheets.
Panel 1: [framing, who is on the left, who is on the right, what happens].
Panel 2: ...
Keep each character on their own side of the frame in every panel. No text but the panel numbers.
```

## Rules
- Do not put a detail on a sheet that must not be in the film. The sheet leaks.
- If faces drift in the drafts: add a face close-up panel and describe the face in words in the shot prompt.
- Offer 2 to 4 options for each design. The director picks.
