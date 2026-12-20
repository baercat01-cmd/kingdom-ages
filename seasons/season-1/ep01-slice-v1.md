# Episode 1 · The slice: the opening and the elders at Samuel's door

Cody, 2026-12-19: go deep on one hard scene before anything else, so that the easier scenes follow its rules. This file names the scene, the problems it has to solve, and the order of work. Every solution goes into `bible/style/production-recipe.md`. Rules: `CLAUDE.md`, "How we build".

## Part A · The opening (sets the tone): 01-001, paid off at 01-163 and 01-164

Cody wants the opening worked out first, because it sets the tone for the series.
- **01-001 (5 s).** An extreme close-up on a 100 mm lens, locked off, with blue-grey light before sunrise and no sun. An old man's hand rests on a rough standing stone, the thumb in a shallow hollow. Lichen, and wind in the grass beyond. The hand starts to leave, then stops. No face, and the only sound is wind.
- **01-163 and 01-164, at 12:13.** The payoff. Samuel walks alone at first light, the camera following (`D1_163_ridge_road_first_light`). He puts his hand on the stone and his thumb finds the hollow. Now we see his face. The hand, the hollow and the angle must match 01-001 exactly.

Problems it solves:
- an AI hand in macro, the hardest thing to make look real;
- skin, stone and lichen texture at full screen;
- tiny, natural motion;
- pre-dawn light that isn't golden hour;
- a match across 12 minutes of film;
- the lead walking on a follow shot;
- the show's first frame, which is the look and the title mood.

## Part B · The elders at Samuel's door (01-122 to 01-135): talking, crowds, acting


This is about 64 seconds and 14 shots at Samuel's house in Ramah, in daylight. The elders climb to the town and fill the yard, Samuel comes out, the Ephraim elder asks for a king, and the farmer tells of the failed hearing. It is the turn of the episode, and it holds nearly every problem the rest of Episode 1 will meet:

- **A lead in motion.** Samuel's trained face has to hold steady through walking, turning and touching. That is the project's biggest unproven risk.
- **Crowd movement.** The elders climb and enter the gate on a follow shot (01-122) and fill the yard and lane. Many bodies move without melting or cloning.
- **Contact between two people.** Samuel touches the Ephraim elder (01-124): two faces in one frame, under the two-face rule in `character-pipeline.md`.
- **A long speech.** The Ephraim elder speaks for 14 seconds in one take (01-127). That tests lip sync and voice emotion over a long line.
- **Acting with no words.** Samuel's silent close-ups (01-128, 01-133) have to carry hurt and thought. The acting test found the bodies under-acted.
- **A dialogue exchange.** Samuel and the farmer trade short lines (01-129 to 01-134) across reverses, which tests eyelines, the 180° line and cutting rhythm.
- **Faces in three tiers.** Samuel has a trained model. The Ephraim elder and the farmer are carried-over faces from the casting. The crowd of elders uses no face models.
- **Continuity.** Costumes, the farmer's shoulder mend and staff, sun direction and dust have to match across every cut.

**Added from the Codex producer audit** (`reviews/process-audit-2026-12-19-codex.md`, 2026-12-19), worked into the steps below:
- **Direct by ear.** A human guide read of the lines is compared blind with the generated takes; voices and pauses are chosen by listening, not by score (step 1).
- **The accusation over Samuel's face.** Try 01-127 with the elder's speech heard over Samuel taking it in, as an alternative cut beside the on-screen version. Samuel's replies stay on screen, so mouth timing still gets solved (steps 3 and 5).
- **Reuse the acting-test shots where they work** (`KingsData\renders\acting-test-01\`), before making new ones (steps 4 and 5).
- **One comparison at a time** on the hardest shot, the elder's step forward. If he still won't move, change the staging or how the movement is driven before paying for more takes (step 5).
- **A spend limit and shutdown plan** agreed with Cody before every rental: card, hours, cost cap, and who terminates it when (all GPU steps).
- **The audience test.** When the scene is finished, Cody shows it once at normal speed to three people who haven't read the script, and asks what changed for Samuel and where they stopped believing it (Done looks like).
- **Cost per finished minute.** Claude and Codex usage, the full rental bill, discarded takes and Cody's hours, tracked in the recipe.

Night and firelight are not covered by either part. The fire scene at the spring (17a) is the second slice, once this recipe holds.

## Order of work

Each step is finished before the next starts.

1. **Voices.** Final-quality takes for Samuel, the Ephraim elder and the farmer, with emotion direction per line (`seasons/season-1/ep01-hearing-performance-v1.md` and the acting-test notes). Pick voices that stay the same in every later scene.
2. **Cameras and blocking.** Check every camera in `ramah_samuel_house.blend` against the shot list, and set marks for every actor.
3. **Animatic.** Cut this scene from the full Episode 1 animatic, with the final voices in place. Cody watches it and the pacing is locked.
4. **Stills.** Make one key frame per shot: the face model for Samuel, the reference edit for the carried-over faces, and no face model for the crowd. Run face_match on each and check them by eye at full size.
5. **Motion.** Turn each still into a video clip, with lip sync on the speaking shots. Test two or three tools on the hardest shots (01-122, 01-124, 01-127) before choosing.
6. **Picture lock.** Cut the clips to the animatic timing.
7. **Music.** Write it to the lock, following the spotting notes from the animatic.
8. **Sound and mix.** Yard ambience, footsteps, crowd murmur, then voices, music and effects balanced together.
9. **Grade.** Look v2, then the final colour.

At each step, write what worked, what failed, the settings and the cost into `bible/style/production-recipe.md`. Cody approves at the animatic (step 3), the stills (step 4) and the finished scene. Each rental is agreed beforehand with a spend limit and a shutdown plan.

## Done looks like

The finished 64-second scene, at final quality, that Cody is happy to publish. It has passed the audience test: three people who haven't read the script watch it once at normal speed and say what changed for Samuel and where they stopped believing it. Beside it, a recipe that another session could follow to make the next scene without asking anything.
