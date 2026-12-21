# Shot prompt (Kling 4.5)

One prompt for each take. Write the parts in this order. A prompt replaces all that a film crew knows, so long is fine.
The model has no memory between takes. Write the current state again in every prompt.

```
REFERENCES
<<<image_1>>> is the reference sheet of [name A]. <<<image_2>>> is the reference sheet of [name B].
<<<image_3>>> is the place. <<<image_4>>> is the storyboard: use panel [n] for framing only.
The sheets are design reference only. They are never shown in the film. People and the place look exactly like their pictures.
Poses, framing and action come only from this text.

LOOK
[line, fills, shadow, how motion is drawn. e.g. 2D hand-drawn cel anime, clean ink line, flat fills, one hard shadow tone,
animated on twos, smear frame on the fastest move]. Stay 2D. Never a 3D or CG look.

STORY RULES
1. [rule]  2. [rule]  3. [rule]

STATE NOW
[name A]: [costume, wounds, what is in each hand]. [name B]: [same].

STAGING
[name A] stays on the LEFT of frame. [name B] stays on the RIGHT. The camera never crosses the line between them.
Each strike: a clear wind-up, then the hit, then a new situation. [what a hit costs: a step back, a crack, a dropped prop].

SHOTS (times are absolute, counted from the first frame)
0.0 to 2.5 s. [framing]. [camera move]. [action]. [sound].
2.5 to 5.0 s. [framing]. [camera move]. [action]. [name A] says, [feeling], to [name B]: "[line]".
5.0 to 8.0 s. ...

LIGHT
[direction, colour, what changes].

SOUND
[the order of sounds, each one described by comparison: "like a wet rope pulled tight"]. No music.

LOCKS (say the facts again, then the bans)
Exactly [N] people in the whole take: [names]. [name A] always on the LEFT, [name B] always on the RIGHT.
[name A]: [3 features that never change]. [name B]: [3 features that never change]. [prop] stays in [name]'s [LEFT/RIGHT] hand.
[N] shots, [N-1] hard cuts.  (or: One camera from the first frame to the last. No cut.)
No text on screen. No extra characters. No change of costume or hair. No music. Only one flash frame on an impact, at [second].
Eyes stay narrow, of ordinary size. Real speed, no slow motion.
```

## Pick the shape of the take first
1. CUTS. Many short shots with hard cuts. Best for a story beat or a talk scene. Say the count: "Six shots, five hard cuts."
2. ONE TAKE. One camera, no cut. Best for a fight or a chase. Split it into segments of 4 to 8 s. Each segment starts with the end of the one before, word for word. Each camera line ends with "no cut".
3. MONTAGE. 15 or more shots of about 1 s, on the beat. Best for a trailer. Highest risk: shots merge. Give a timetable.

## Check before you pay
```bash
python3 scripts/preflight.py prompt.txt --seconds 12 --refs 4
```
It must print PASS. Speech limit: 2 words for each second of the timed line.

## Settings
- Drafts: `resolution: "480p"`, `draft: true`. 3 takes for each shot: 2 with `prompt_mode: "precision"`, 1 with `prompt_mode: "director"`.
  - precision = the model follows the prompt as written.
  - director = you give the idea, the model adds shots and camera. Good for a surprise.
- Final: `draft_job_id` of the picked draft, `resolution: "1080p"`.

## Tips that came from real films
- Give one hard move its own named part above SHOTS (example: THE DODGE): the order of events, what must not happen.
- Ask for an "impact frame" by its second: one or two frames of flat black and white on the contact.
- LEFT and RIGHT in capital letters, the same in every part.
- Inside the timed lines, call each person by NAME only. A second description makes a second person.
- If the picture already shows the character, do not describe the look again at length. Describe only what changes.
- Name a prop again in every timed shot where it must be seen.
- Give each spoken line a feeling. The word "calm" makes voices flat.
- Keep the peak of a fight under 2 seconds.
- Music can appear when you forbid it. Check the sound of each take with a speech or audio model, or ask the director.
- If references fail to hold a character: use the fallback. Put one wide numbered sheet as the start frame, tell the model
  "hold the sheet still for the first 6 frames, then hard cut into the scene and never return to it", and set `trim_start` in `plan.json` to cut it off.
