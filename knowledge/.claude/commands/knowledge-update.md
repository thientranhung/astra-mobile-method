---
description: Pull Hùng Hoàng's pm-assistant-mcp, review what changed in its knowledge docs, and update astraler-pm-kb after the admin approves.
---

Update the company PM knowledge base from upstream. Reply in Vietnamese. Stop where it says stop.

1. Read `content/UPSTREAM.json` (`local_clone`, `subdir`, `commit`).
2. `git -C <local_clone> pull --ff-only`. Report the new HEAD. If it fails, stop and show the error.
3. `git -C <local_clone> log --oneline <commit>..HEAD -- <subdir>` and
   `git -C <local_clone> diff --stat <commit>..HEAD -- <subdir>`.
   No change under `<subdir>`: say so, list any commits that touched other parts (tools, skills: those
   are ported into the plugin repo, not here), update nothing, stop.
4. For each changed document, read the diff and summarise in plain words what knowledge changed
   (new playbook, revised rule, removed section). New or changed PDFs: say whether
   `images/manifest.json` needs a new image.
5. Copy upstream into `content/upstream/`: `rsync -a --delete <local_clone>/<subdir>/ content/upstream/`.
   Set `commit` and `synced_at` in `content/UPSTREAM.json`.
6. `node sync/sync.mjs --dry-run`. Show the files it would push and delete.
7. **Stop.** Ask the admin to approve the push. Without a clear yes, leave the working tree as it is
   and finish.
8. After approval: `node sync/sync.mjs`, then `node sync/images.mjs` if images changed, then
   `node eval/run-eval.mjs`. Compare the eval with the last result in `docs/`; a drop in recall is
   reported before anything else.
9. Commit: `feat(content): sync upstream <old>..<new>` with the summary from step 4. Push only if the
   admin asks.
