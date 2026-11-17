# Manimble deck instructions for any AI agent

This is a Manim Slides deck, opened in Manimble when the user edits it on macOS. It is designed to remain editable as Python code across ChatGPT, Codex, Claude, Claude Code, Hermes and other LLM agents.

1. Keep each slide as a class with `construct(self)`. Use `self.play(...)` to animate and `self.next_slide()` between presentation builds. Keep `order.txt` updated.
2. Use literal positions and one expression per individually editable object. Preserve generated `# manimble` comments, class names, slide markers and helpers unless the edit requires changing them.
3. When Manimble is running, modify **`MANIMBLE_DECK` only** and do not modify `MANIMBLE_ORIGINAL_DECK` simultaneously. Let Manimble render. The user must choose **Save to Original** before committing from the repository.
4. Manimble may link subfolders of its working copy directly to the original project. Do not mutate linked directories assuming Revert will undo them.
5. Prefer BioCartoon assets already present, with license, credit, ID and SHA-256 documented. Search with official `biocartoon search`; the parent project supplies local `scifig assets biocartoon-acquire <ID>` inside its venv. Manimble also has its own BioCartoon search/insert panel and SVG/PNG fallback.
6. Source remains Python, video delivery defaults to MP4 and optional GIF is derived from MP4. PPTX export does not preserve native Manim animation.
7. Never invent a mechanism or treat an icon as experimental evidence. Classify important visual elements as DATA, MODEL or ILLUSTRATION.
8. If the parent repository is available, read its root `AGENTS.md`, `docs/AGENT_WORKFLOW.md` and `docs/MANIMBLE_PRODUCTION_PLAYBOOK.md`; these remain authoritative.

Do not claim the slide is rendered or visual-QC-validated without a real render.
