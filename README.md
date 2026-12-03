# Custom agent skills

Reusable agent skills for technical work, research, and writing. Each directory under [`skills/`](skills/) contains its instructions and any supporting files.

## Install for Codex

Clone the repository or open an existing checkout, then run these commands from its root. Rerunning the copy refreshes the installed files from the checkout.

```sh
mkdir -p "$HOME/.agents/skills"
cp -R skills/. "$HOME/.agents/skills/"
```

To install individual skills, copy only their folders. To scope skills to a project, use the project's `.agents/skills/` directory. Open a new Codex chat and try `$draft-with-intent` to confirm discovery.

## Use in Codex Cloud

Add this GitHub repository to a reusable environment. In the setup chat, ask Codex to run the install commands from this repository's checkout. Publish the environment and check discovery in a fresh task. When the skills change, update the checkout, run the install again, and republish the environment. [Codex Cloud environment guide](https://learn.chatgpt.com/docs/environments/cloud-environments)

If a skill is missing from the Cloud catalog, name its file directly in your task prompt. For example, ask Codex to read `skills/draft-with-intent/SKILL.md` in the `custom-agent-skills` checkout and follow it. [Cloud skill discovery issue](https://github.com/openai/codex/issues/52266)

## Tool dependencies

Most skills contain only instructions. `autotoc` needs the [AutoTOC CLI](https://github.com/kevinsullivan0/autotoc). `delegate-to-antigravity` requires the Antigravity CLI and its local `codex-delegate` agent configuration. `ipynb-inspector` uses Go to build its notebook reader from the bundled source. `markdown-to-pdf` needs the `mdtopdf` wrapper around Quarto and Typst. The supervised-run instructions in `intent-and-completion` use the bundled `verified-research-run` skill, which requires Python 3.9+ and a configured local Codex CLI. Its optional QCA-Weave adapter also requires the corresponding project toolkit.

## Upstream skills

These companion skills are available directly from their upstream repositories. The commands use GitHub CLI with `gh skill` support and pin the upstream revisions so the same files can be installed again. A Cloud environment must allow GitHub API access to run these commands.

```sh
matt_ref=bbadaa631c37af594e5a05c9cefacd9956136b18
for skill in engineering/domain-modeling engineering/grill-with-docs productivity/grill-me productivity/grilling productivity/handoff; do
  gh skill install mattpocock/skills "skills/$skill" --pin "$matt_ref" --agent codex --scope user </dev/null || break
done
gh skill install obsidianmd/obsidian-skills plugins/obsidian/skills/defuddle --pin 9c9560a870fd490b0e1a847f2c8401a50e2d931d --agent codex --scope user </dev/null
gh skill install vercel-labs/skills skills/find-skills --pin e7fd0e9e52f029fe87729d8185cb8caf7049f678 --agent codex --scope user </dev/null
gh skill install DietrichGebert/ponytail skills/ponytail --pin ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10 --agent codex --scope user </dev/null
```
