# Setup: the project's knowledge

> Part of `/astra-mobile-setup`. Read it in first-time setup, and in `refresh` when the folder has no `knowledge/` yet.

### Step 9b: Build the project's knowledge (required)

The project's knowledge is the folder `prj/<slug>/` in Astraler knowledge (`https://knowledge.astraler.com`,
one Cloudflare AI Search for the company). Nothing has to be created or connected for it: no Tech lead
step, no project Worker, no project key. Run this step in first-time setup, and in `refresh` when the
folder has no `knowledge/` yet.

1. **Build the markdown.** Look for the project's documents: the folder with the most `.md` files
   carrying a `status:` frontmatter (often `docs/` or `docs/<version>/`). Then follow
   `/astraler-knowledge-init --source <folder> --project <slug>`, then the first `/astraler-knowledge-project update`. If the
   slug already has `prj/<slug>/` in Astraler knowledge, init asks the PM whether it is the same app.
   No documents yet: create `knowledge/` anyway with `docs/` as the source; documents the skills write
   later go there (`standards/README.md` § Filing a document, step 6).
2. **Publish.** Show what the first `update` produced, then `push` once the PM approves. `push` packs a
   batch for the knowledge admin, who uploads it.

Explain it to the PM in plain words, without `knowledge/`, cards or hashes: the project's knowledge lives in
markdown in the repo, gets checked and summarised, and the knowledge admin adds it to Astraler knowledge
for everyone who works on the app.
