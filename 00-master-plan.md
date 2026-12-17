# Master plan

Think the whole thing through before building anything. This doc is the map: the whole era, how the story is cut into seasons, what "the world" means, the order we build it in, and who (which AI) does what.

Status: **draft for Cody's review.** Nothing below is locked until it moves into the README charter.

---

## 1. The whole story at a glance

The era runs from about 1100 BCE ("no king in Israel", Judges 17–21) to 586 BCE (Jerusalem burns, 2 Kings 25): about 500 years, 3 kingdoms (united, Israel, Judah), roughly 42 kings, and 3 superpowers rising and falling around them.

One sentence a narrator can say: **A hill-country people demands a king, gets three great ones, splits in two, and then gets crushed between Egypt, Assyria and Babylon, and the Bible is the record of why.**

Full context (every neighbouring kingdom, the king list, the chronology anchors, the scholarly debates, the anachronism traps) is in `research/era-context.md`. That file was researched independently by Codex (gpt-6.3-astra) and then cross-checked.

## 2. Seasons (proposed)

Each season = 5–7 shorts, which stitch into one long-form episode. Twelve seasons ≈ 60–80 shorts.

| # | Season (working title) | Text | Superpower backdrop | Signature artifact / site |
|---|---|---|---|---|
| 0 | No King in Israel | Judges 17–21, 1 Sam 1–7 | Egypt in retreat, Philistines expanding | Shiloh burned; Medinet Habu Philistines |
| 1 | The King Who Hid in the Baggage | 1 Sam 8–15 | Vacuum, no empire nearby | pim weights; Michmash pass |
| 2 | The Shepherd and the Madman | 1 Sam 16–31 | Vacuum | Khirbet Qeiyafa; Gath |
| 3 | Two Houses at War | 2 Sam 1–10 | Vacuum | Pool of Gibeon; Jebusite Jerusalem |
| 4 | The Sword Never Leaves Your House | 2 Sam 11–24 | Vacuum | City of David |
| 5 | Gold, Wisdom, and the Bill | 1 Kings 1–11 | Vacuum ends; Egypt stirs | Temple (reconstruction); Gezer gate |
| 6 | The Split | 1 Kings 12–16 | Shishak invades | Bubastite Portal |
| 7 | Ahab, Jezebel, and the Prophet in the Wild | 1 Kings 16–22, 2 Kings 1–3 | Assyria arrives | Kurkh Monolith; Mesha Stele; Samaria ivories |
| 8 | Jehu Drives Like a Madman | 2 Kings 4–13 | Aram and Assyria | Tel Dan Stele; Black Obelisk |
| 9 | The Lion Comes for Samaria | 2 Kings 14–17 | Assyria at full strength | Fall of Samaria 722 |
| 10 | Hezekiah and the Siege | 2 Kings 18–20 | Sennacherib | Lachish reliefs; Siloam tunnel |
| 11 | The Last Kings | 2 Kings 21–25 | Babylon | Lachish letters; Jerusalem 586 |

Release order isn't locked. Season 1 or 2 is the natural pilot, but a pilot could also be one standout story pulled from any season, such as Rizpah or the pim.

## 3. The structure that makes it ours: throne line + ground line

The original "bottom to top" idea still works, and it works better here, because **the text itself names the ordinary people.** Each season runs two lines that cross:

- **Throne line**: kings, generals, prophets.
- **Ground line**: real people the text names at the edges, such as Doeg the herdsman, Abiathar the surviving priest, Rizpah, Abigail, Uriah the Hittite, the wise woman of Tekoa, Ziba the servant, Obadiah hiding 100 prophets in caves, Naaman's captive servant girl, the four lepers at Samaria's gate.

Rule: **use a real named person before inventing a composite.** Composites (a Philistine smith, a Bethlehem shepherd boy) are allowed only as tagged DRAMATIZED viewpoint characters who never change what happens.

## 4. What "building the world" means

Six layers, all in `bible/`. Every one of them spans the whole era, because the sets change over 500 years.

| Layer | What it holds | The movie-set idea |
|---|---|---|
| Timeline | Every event, dated, tagged, cited | The shooting schedule |
| Places | Each location **per era**: Jerusalem as a Jebusite fort, then David's city, then Solomon's temple-city, then Hezekiah's walls, then ruins | Standing sets that age |
| Peoples | Israelites (Iron I hill farmers, then Iron II city Judahites), Philistines, Arameans, Moabites, Edomites, Phoenicians, Egyptians, Assyrians, Babylonians | Costume and props departments |
| Cast | Real figures with **age stages** (David at 15, 30, 50, 70), wants, fears, connections | Locked character sheets |
| Daily life | Food, money (no coins: weighed silver), work, law, worship, death | Background extras and set dressing |
| Style | One camera language: lenses, colour grade, light, weather, how God is shown | The director of photography's rulebook |

## 5. Build order

Plan the whole era thin first, then go deep where production starts.

1. **Whole-era context**: `research/era-context.md`. *(This step: Codex draft, Claude cross-check.)*
2. **Whole-era timeline**: every season's events, tagged.
3. **Peoples**: costume and props for all ~10 cultures. These get reused in every season, so they come early.
4. **Places**: every location listed for all eras; full sensory and visual write-ups for Seasons 0–2 first.
5. **Cast**: everyone listed; full sheets plus age stages for the Season 0–2 cast first.
6. **Daily life** and **Style**.
7. **Tool pipeline**: test which tools can hold a face and a costume steady across 20 shots *before* locking the visual guide.
8. **Pilot plan**, then scripts.

## 6. Who does what

| Who | Job |
|---|---|
| Cody | Decides, narrates, does the final check of verses against the text |
| Claude (Claude Code) | Showrunner and bible keeper: structure, writing, scripts, keeping the repo the single source of truth |
| Codex (gpt-6.3-astra) | Independent research passes and the **fact-check reviewer**: every citation is checked by a model that didn't write it |
| ChatGPT | Character sheets and reference images (strong at holding a face from a reference image) |
| Free / open-source tools | Video, character voices, editing. Chosen in step 7, not before. |

Fact-check loop for every episode: one model writes, the other model checks each citation, and Cody spot-checks the verses on biblegateway.com. Only then does the "What's Real" comment get written.

## 7. Repo layout

```
README.md            charter, truth tags, file index
00-master-plan.md    this file
01-research-map.md   sources, where to read them, under-told stories
research/            era context and deep-dive notes, one file per topic
bible/               timeline, places, peoples, cast, daily-life, style
seasons/             one folder per season: outline, scripts, shot lists, What's Real
```

Images stay out of git. They'll live in a `references/` folder synced by OneDrive and listed in the bible by filename.

## 8. Where this could go

The world bible is the asset. Everything below draws on it, in this order. Each step is gated by the one before it.

| Stage | What | Gate |
|---|---|---|
| 1 | Channel: Shorts reach, long-form ad revenue | — |
| 2 | Sponsors that fit: Bible apps, history and learning apps, study tools | Steady views on long-form |
| 3 | Patreon or membership: maps, "What's Real" deep dives, early episodes | People asking for more |
| 4 | Curriculum: homeschool or church small-group version of each season (videos plus study guide) | A finished season with a following |
| 5 | Interactive atlas or app: timeline, map, people and places all linked, with every claim tagged and cited | An audience that already uses the bible |
| 6 | Game | Only if 1–5 show real demand. It costs 10–100× everything else combined. |

**The one cheap thing to do now:** write the bible so a program could read it later. Every person, place, people and event gets a stable ID (`person/saul`, `place/gibeah`, `event/battle-of-gilboa`) and a short header with its dates, truth tag and sources. It costs nothing extra to write this way, and it turns the bible into the database an atlas, app or game would need. It also makes Cody's own research easier, because Claude can search, link and check the bible like a knowledge base.

## 9. Open decisions for Cody

1. Is the 12-season cut right, or should seasons follow the kings differently (for example, Elijah and Elisha as their own season)?
2. Which season or story is the pilot?
3. Do we cover Chronicles' extra material (David's temple preparations, Manasseh's repentance in 2 Chr 33) where Kings is silent? (Suggested: yes, tagged by book.)
4. Do the prophets get screen time as characters (Nathan, Elijah, Isaiah, Jeremiah)? (Suggested: yes, since they're the narrators inside the story.)
5. Hardware: is there a PC with a decent graphics card? That decides which free video tools are possible.
