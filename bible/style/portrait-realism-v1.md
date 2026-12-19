# First portrait and close-up review

Use at character pipeline steps 2, 4 and 5. Saul's K-to-L test showed how repeated edits can exaggerate surface patterns. Carry forward the photographic approach. Each character keeps their own features, colouring, age, hair and dress.

## Before generating

Read the cast file, stage, people and scene. Fill in age, time outdoors, grooming, garment construction and recent activity. Separate scriptural details from plausible choices. A traveller three days into a search and a guest just arrived from home can wear the same tunic with different wear and dust.

For a new look, compare with a real photograph in similar light. Study where detail fades, where skin catches light and how hair groups together. Keep outside faces out of the identity references and training set.

## First-pass prompt

Use once alongside the character description. Replace brackets with specific observations. Omit irrelevant clauses. Keep local prompts positive.

> Candid photograph of [character at this stage] caught [small action] in [light and place]. Focus on the near eye with gentle falloff. Natural facial asymmetry, soft skin between expression lines, slight variation in colour and sheen across nose, cheeks and temples, [age and exposure appropriate to this person]. [Hair type and style] with irregular groups of strands, fine tapered edges and quiet areas in shadow. [Garment and fibre] with weight in the folds and [localized evidence of use].

For facial hair, specify growth direction, areas of lighter coverage, mixed strand lengths, subtle variations within the person's hair colour and a few irregular tips. Match the grooming habit. A maintained beard can still have a soft edge.

Check the complete prompt before running. The existing Look v1 proposal and tools/look.py include sun damage and age spots by default. Use age-specific wording for new portrait prompts. Check automatic additions before using that preset on younger faces.

## Review the first portrait before expanding the set

| View | Check | Response if it fails |
|---|---|---|
| Normal viewing size | Identity, age, silhouette, expression and plausible light | Return to the approved base if the face or build drifts. |
| 100% forehead, eyes, cheek and neck | Eye detail, fine creases, smoother areas, local shine | Flag repeating loops, uniform grit, waxy smoothing or identical texture across regions. |
| 100% hairline, brows and beard if present | Fine tips, dark masses, varied spacing and density | Flag bright wire outlines, repeated ringlets and uniformly sharp strands. |
| 100% collar and shoulders | Seams, cloth weight and wear at contact points | Flag identical fraying along every edge or fabric that repeats the skin pattern. |

If only surface texture fails, keep the source. Compare a light and a moderate finish on matching crops. Reduce the contrast of repetitive fine detail selectively, preserve the eyes, lips and silhouette, and add only enough fine grain to unify the image. Check both full frame and 100%. Keep the least processing that works. Avoid stacking finishes. Return to the cleanest source if successive edits amplify a defect.

Record the winning prompt, source version, remaining limits and finish settings with the shot notes. Keep raw and finished files distinct. Check the first difficult lighting setup in the planned batch before repeating a treatment across it. Continue the existing approval and identity checks.
