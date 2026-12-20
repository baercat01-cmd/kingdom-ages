# Episode 1 • Cast and wardrobe review

[Beersheba](01-beersheba.jpg) · [Samuel and Jonathan](02-leads.jpg) · [Full-screen texture](03-texture.png)

Working references only. No new faces, approvals or changes to production files. All episode numbers below use the 01 prefix. Two-digit numbers are model tests. Wear codes follow the [episode notes](../../../seasons/season-1/ep01-continuity.md). Use [Draft 7](../../../seasons/season-1/ep01-script.md) for dialogue and the [shot CSV](../../../seasons/season-1/ep01-shots.csv) for numbering.

## Full-screen review

Hold the finish. Both native 16 fps reviews are 768 × 432. Full HD displays each dimension at 2.5 times its source size. In the comparison, hard curl boundaries, low facial detail in the wide and periodic strands in the witness’s rim light already occur before finishing. The export softens the forehead creases while the pattern survives. Samuel has softer contrast in a closer composition. Lighting alone cannot be isolated from this comparison.

Use the same short section, composition and grade to compare the source against an export with global diffusion disabled. First check stationary facial texture, then compare limited directional blur only during movement. Inspect the detailed areas at playback size and 1:1. If the source still looks coarse, test higher native resolution before adding sharpening or further diffusion. Preserve flyaways, pores, real yarn and shadow detail. Avoid enhancing the bright outline around the scalp. Keep performance and image approval separate.

The [texture sheet](03-texture.png) pairs original ComfyUI output frames with matching frames of Beersheba-hearing-v4 and Samuel-lamplight-v1. Zero-based source to export pairs are 005 32→32, 014 14→213 and 143 20→20. Same 250 × 120 window on both sides enlarged twice for inspection. This compares the combined finish and encode, not individual filters.

## Hearing

- **005–009.** Use [the casting folder](../beersheba-casting-v1/) and 02-joel-v2. Three witnesses stand with one farmer. The additional two witnesses and attendant are provisional crops from 006-v2. Keep the attendant’s brown sleeve and wrist continuous into 011. The farmer’s right hand holds the staff in the 006-v2 concept. Follow [v10 blocking](../../../blender/sets/beersheba_hearing_v10.md) instead, staff left and right hand free for shoulder contact. On the farmer’s right shoulder follow [the mend study](../beersheba-casting-v1/shots/farmer-repair-study-v1.png). Reject the conspicuous patch in the wide. Keep Joel’s subtle mole on his anatomical left. Never mirror the portrait.
- **010–014.** Assign the oldest witness to both 010 and 014 even though both CSV character cells are empty. Include the landowner’s attendant in 011 alongside Joel. Verify signet hand, cream cuff versus brown sleeve, cloth pouch, mantle fold and release. Hold the indigo shoulder on Joel’s side of the reverse and match Abiah’s look to the hand. Compare the same witness hairline and grey tunic at both ends. The short v4 edit skips part of these motions.
- **015–019.** Check the appeal, the next petitioner moving around the witness, then the farmer leaving with all three witnesses. The next petitioner still needs a matched face and costume where visible. The hearing review does not cover this exit. For the farmer’s later appearances check 022, 064, 095, 097, 100, 122, 130, 132, 135, 181 and 196. Retain the face and mend as the southern elder, increasing road dust at camp. The sleeve and cloth bag are the main insert corrections.

## Lead tests

**Samuel.** The [original run](../../../training/samuel-old/v8-daylight-v1/samuel-v8-1250-scenes-v1-16.csv) passed 14 of 16. [Retry](../../../training/samuel-old/v8-daylight-v1/samuel-v8-1250-scenes-v1-retry85.csv) recovered 14. Sunset full figure 11 failed twice and the [other seed](../../../training/samuel-old/v8-daylight-v1/samuel-v8-1250-scenes-v1-seed2-70.csv) yielded no detected face. A small face warrants a closer comparison before retraining. Test 11 is a stress case for 213–220, not an episode shot failure. Verify the long grey hair tied low, full beard, healed outer left brow scar and intact cream mantle with one narrow dark-red hem band. Some samples move or multiply the band. Keep the staff, walking proportions and scar consistent through 123–135, 163–165, 168–203 and 246–251. At 143 and 148–152 check the lamp and sleeve, including excess light on the crown. At 208–212 check the moonlit profile. Reserve 080, 081, 084 and 085 for the middle-years judge. Use the child design for 146–147 with loose hair, linen ephod and no scar. See [Samuel](../../../bible/cast/samuel.md).

**Jonathan.** The [v7 run](../../../training/jonathan-youth/v7-daylight-v1/jonathan-v7-1000-scenes-v1-16.csv) missed lamp tests 01, 03 and 04. The [loose comparison](../../../training/jonathan-youth/v7-daylight-v1/loose-review.csv) passed 01, 05 and 09 against A. Original and loose scores use different references. No loose full figure, lamp profile, harsh-noon or speech proof is established here. Keep the [newer direction](../../../HANDOFF-ep01-cast-v2.md) over the old knot language in the cast biography and all eight prompts. Age 18, uneven loose dark waves, low volume at temples, light moustache, sparse chin growth, plain short undyed wool tunic, cord belt and bare feet. No bun.

| Shots | Required check |
| --- | --- |
| 065, 070, 072 | Oven and lamp, same face through fast speech and a turn toward Saul. Retest the failed night profile and full figure. |
| 112, 114, 116, 121 | Dawn bow, handoff of water jar, shoulder height beside Saul, profile and departing eyeline. Keep the same fringe across the group and singles. |
| 206 | Night return with full jar. Check both hands, hair silhouette and tunic against 116. |

Source plates use existing portraits, 005-v2, 006-v2 and 11.png from the hearing review. Lead comparisons use samuel-ref-v8, Jonathan-A-loose-v1 and existing local KingsData/look samples. [Source index](source-index.jpg) includes the superseded Joel for comparison only. [Test thumbnail index](review-index.jpg) shows the original Samuel and Jonathan grids and the available integration stills.
