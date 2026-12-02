# InfectioCore
A static, lecture-first infectious disease study app. No server, accounts, external packages or API keys required.

## Run locally
Open `index.html` directly in a modern browser. All study content is embedded. Offline installation requires an HTTPS site or localhost. For local PWA testing, run `python -m http.server 8000` in this directory and open `http://localhost:8000`.

## GitHub Pages
1. Create a GitHub repository (e.g. `InfectioCore`). Public repositories are generally eligible for free GitHub Pages; ensure you have permission to publish course-derived material.
2. Upload the **contents** of this folder into the repository root, not a nested folder. The important runtime files are `index.html`, `manifest.webmanifest`, `sw.js`, `icon.svg`, and both PNG icons. The data and text source files are optional editable authoring material.
3. Go to repository Settings → Pages → Build and deployment → Source: Deploy from a branch → `main` and `/ (root)` → Save.
4. Once GitHub deploys, use the Pages URL shown in Settings (usually `https://YOUR-USERNAME.github.io/InfectioCore/`).
5. Use the browser install action (or iOS Safari Share → Add to Home Screen) if available. After an online load and successful service worker cache, core study features are usable offline. External guideline links require internet.

## Study modes
Rapid MCQ, free response with self-grading, flashcards, three-step case vignettes, review due/missed/bookmarked prompts, reference atlas, comparison tables. Each MCQ provides immediate feedback. Keyboard 1–4 and Enter (outside text fields) support rapid sessions. Free-response grading is manual, not AI grading. The course-linked filter includes profiles with supplemental clinical details; it does not imply every field is in the cited lecture. Supplemental-only means no lecture reference.

## Data and editing
`data.json` is the structured content; the included pipe-delimited text files are the authoring inputs. The runtime embeds the JSON in `<script id="dataset" type="application/json">` for offline and direct-file access. Use `python update_data.py` after editing the JSON (the authoring text files are snapshots; changing them alone does not change the app). Increment the cache name in `sw.js` when deploying updates. Question identifiers depend on record IDs: preserve IDs to retain progress compatibility. The app stores progress in localStorage on the current origin; no cross-device synchronization or accounts. Export/import progress in Sources & backup to transfer devices. A backup replaces progress rather than merging it.

## Scope and limitations
Original educational paraphrases from 20 supplied PDFs (871 pages) plus supplemental medical knowledge and selected CDC, IDSA and drug-label references. No source PDF or slide images are bundled. References are topic-level page ranges; this is not a complete reproduction of every slide, and some clinical material is not present in the course PDFs. Rapid prompts are generated from curated fields; case steps are separately authored. Distractors are drawn from related profiles, so some overlapping clinical facts can exist: select the best complete match. The case explanations explain the correct reasoning; some distractor notes are general rather than fully individualized. No real patient data, dosing calculator, prescribing recommendation or exhaustive product-label contraindication list. Current guidelines and supervision are required for real care. Some legacy agents appear for course recognition rather than current prescribing. Review before sharing publicly.
