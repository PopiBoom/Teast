---
name: kling
description: Turn a story idea into an anime film with Kling 4.5 on Higgsfield, in 4 steps. Claude asks for the story and the styles you like, makes the character sheets, writes the prompt for you to approve, then makes a cheap draft and the final. Trigger on /kling, "direct an anime", "make an animated scene", "animate my story", "manga to anime".
---

# Kling Anime Director (/kling)

Four steps. The user approves at the end of each one.

1. **Story** - what do you want it to be?
2. **Character sheets** - who is in it?
3. **Prompt** - the plan, shot by shot. You approve it.
4. **Make it** - cheap draft first, then the final.

Needs: the Higgsfield connector in Claude, `python3`, `ffmpeg`.

Talk to the user in short, plain sentences. Show only these 4 steps. Do the checks below without talking about them.

## Rules (never break these)

1. Original characters only. No characters from films, shows, comics or games. No real people without their yes.
2. Price first. Before each paid step, get the price from the price tool, show it, wait for a yes.
3. Draft first. 480p draft, then 1080p only for the draft the user likes.
4. Never play sound out loud.
5. Say what you did not check. You see frames. You do not hear, and you do not see motion.

## Step 1. Story

Ask these, in one message:

1. What is the story? One line is enough.
2. Any references or styles you like? Links, pictures, or "like this anime".
3. Who is in it? A photo of you, or a description.

Defaults when the user does not say: 30 seconds, 16:9, one long take.
A real-life setting (a street, a home, a job) makes a good story too. It does not have to be fantasy.

If the user gives reference clips or pictures, look at them first and write down what makes them good: line, colour, camera, effects. Use those words in step 3.

Make a project folder with `plan.json`. Write every prompt and job id into it as you go.

## Step 2. Character sheets

One sheet for each character, 16:9, from `templates/sheet_prompt.md`: front, 3/4, side, back, big face, attack pose, power pose, colours.
One picture of the place, with no people.

- Designed characters: `nano_banana_3`.
- The user themself: `gpt_image_2_6` with their photo as the reference. The photo never goes to the video model, only the sheet.

Keep the cast small. 1 to 3 characters hold best.
Draw the sheets in the look you want in the film. A flat sheet makes a flat film.
No text on the sheet but the name and labels. Text can leak into the film.

Show the sheets. Fix until the user says yes.

## Step 3. Prompt

Write one prompt from `templates/shot_prompt.md`: references, look, story rules, shots by the second, light, sound, locks.
For a fight, or any action, read `references/fight_recipe.md` first.

Add 3 or 4 key frames as extra reference pictures when style matters: the action style, an impact frame, the power-up colour, the scale. Kling 4.5 takes up to 10 pictures, named `<<<image_1>>>` to `<<<image_10>>>`.

Check it before you show it:

```bash
python3 scripts/preflight.py prompt.txt --seconds 30 --refs 9
```

It must print PASS.

Show the user the shot list in plain words, not the whole prompt, and the price from `estimate_video_cost`. Wait for a yes.

## Step 4. Make it

Draft: `kling_4_5_preview`, `resolution: "480p"`, `draft: true`, sheets and key frames as `image_references`.
Use `prompt_mode: "director"` for action. Use `"precision"` when the user must get each shot exactly.

Wait with `jobs_wait`. Download. Look at it before the user does:

```bash
ffmpeg -v error -i draft.mp4 -vf "fps=1,scale=320:-1,tile=6x5" -frames:v 1 strip.jpg
```

Show the draft, muted. Say what is good, what is wrong, and what you did not check.

- The user wants changes: find the row in `references/fixes.md`, make the smallest fix, draft again.
- The user likes it: show the price, wait for a yes, then send `draft_job_id` of that draft with `resolution: "1080p"`.

If the safety filter blocks a draft, the credits come back. Say that fights are fantasy and family-friendly, call a monster "a statue of living glass, not a person", use "strike" for "punch", and send it again.

## Other ways in

- **Manga page to anime:** the user gives a page they own. The panels become the shot list in step 3.
- **Many shots, not one take:** make each shot as its own draft, pick the best take of each, then join them in any video editor.

## Known on 19 Dec 2026 (check with `models_explore`)

- Kling 4.5 Preview: 3 to 45 s. 480p draft or 1080p. Draft costs 1 credit per second.
- Up to 10 reference pictures, or a start and end frame. Not both.
- Sound, voices and music come with the take. Ask for music in the prompt if you want it.
