# saul-servant-v2: face-model training set (E01-53, the servant at about 28)

- **Portrait:** `concept-art/ep01/servant-ref-v2.png` (Cody's yes, 2026-12-20: "That looks a lot better").
- **Set:** 20 Codex images from the portrait in Look v2 (`b1..b4.txt`, made by `training/ep01-sets-tools/gen_servant_v2.py`), film-finished and screened by `screen_servant_v2.sh`: all 19 faces PASS (0.52–0.88), none closer to Saul, Kish, Samuel, Jonathan or any other Ep 1 portrait; 08 (back view) has no face and is kept. Rope belt throughout, no terraces, hands checked by eye. `contact-sheet.jpg`, `screen.csv`.
- **Captions:** `captions.tsv`, trigger `sml_servant`; face details left out so the model learns them under the trigger.
- **Training:** `saul_servant_v2`, laptop GPU via render queue job `q001-saul-servant-v2-training` (`train.sh`, `config.yaml` = `ai-toolkit\config\saul-servant-v2.yaml`, 1500 steps). Lands in `KingsData\trained\saul_servant_v2\` with `.complete` and `test-who.txt`; the queue then makes its four test pictures.
