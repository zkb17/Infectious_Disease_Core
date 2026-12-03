# InfectioCore v2.0

A static, offline-capable infectious disease study site. Curriculum scope: the 20 supplied USUHS PDFs (871 pages). The site contains 145 pathogen/organism profiles, 89 antimicrobial profiles, 73 concepts and 33 three-step cases. Some profiles are deliberately sparse because they are named in an overview table rather than taught in detail. No original lecture PDFs are included.

## Start studying
Open `index.html` in a browser, or deploy all files to GitHub Pages. On the Quiz builder, choose **Precision relationship drill** or a quick preset (Vectors, Histopathology, Microscopy, Reservoirs, Viral genomes, Drug targets, etc.). Set the prompt side, answer side, direction and optional topic filters. For example, choose Pathogen → Arthropod vector, or choose Arthropod vector → Disease / syndrome, and no unrelated categories will be mixed into that session. The standard quiz builder still supports individual-field and topic filters.

Multiple-choice feedback explains each choice; the rapid bank uses curated facts, field-specific teaching notes and context from related profiles. Shared exact/recognized hierarchical associations are excluded from false choices; alternative accepted matches are shown. Some small categories have two or three answer choices. Histopathology and microscopy prompts are text descriptions, not image-recognition stations. The clinical cases have individually written distractor explanations. Free response is self-graded; a switch-to-MC option is available. Sources appear in feedback. Not every generated option has been clinically reviewed, and semantic overlaps can still occur, especially for broader clinical profiles. Educational use only; check guidelines and supervision for clinical decisions.

## GitHub Pages deployment
1. Extract the ZIP locally.
2. Create a GitHub repository, e.g. `InfectioCore`, or use your existing repository.
3. Upload all extracted files to the repository root, replacing the existing files. Delete obsolete v1 `pathogens.txt`, `drugs.txt`, `concepts.txt`, and `cases.txt` if present; they are no longer used.
4. In repository Settings → Pages, select Deploy from a branch, `main`, `/ (root)`, and save.
5. Open the Pages URL. The service worker cache is versioned to v2; reload after the new deployment. A stale page may require closing/reopening the site or clearing the old service-worker cache.

## Progress
Local browser progress is stored separately from version 1, because many question identities, answers and the course scope changed. Existing v1 data is not erased; this edition intentionally begins a new progress record. Export and import v2 JSON backups under Sources & backup. Progress is not synced automatically across devices.

## Editing content
`data.json` is the canonical content database. `index.html` embeds this JSON so the site works without a backend. After editing the JSON, run `python update_data.py` to rebuild the embedded dataset and redeploy. When adding facts, keep the existing IDs stable. The `why` and `fieldSources` dictionaries provide specific teaching notes and page references; `;` separates multiple values for structured association fields. Maintain scope to the supplied lecture topics. The source inventory and external confirmation links are embedded in the app. The v2 service worker caches the app shell after a successful online load; actual installation/offline behavior depends on browser support.
