# Instagram Strategist

A bilingual ChatGPT and Codex skill for planning Instagram posts, reviewing creative work and learning from Insights. Bring a rough idea, a photo, a video, or a few rows of metrics. Start with a single task.

> My first shot is a coffee cup on a windowsill. Turn this into a 20-second Reel about morning light. Give me three openings and a shot list.

> Bu iki Reels videosunu gönderim oranına göre karşılaştır. Bir sonraki videoda tek bir şeyi değiştirecek olsan neyi seçerdin?

## Install

In a ChatGPT or Codex environment with skill installation and GitHub access, paste this request.

```text
Install the instagram-strategist skill from https://github.com/OzanTalu/instagram-strategist-codex/tree/main/instagram-strategist. Validate it and show me an example.
```

For a local Codex setup, download the repository and copy the entire [instagram-strategist](instagram-strategist) folder into `~/.agents/skills/`. Keep the scripts and references alongside SKILL.md. In a new conversation, ask to use Instagram Strategist or invoke `$instagram-strategist`.

## What you can do

| Goal | Workflows |
| --- | --- |
| Plan and research | Profile review, weekly plan, competitor comparison, performance audit |
| Create | Reels, captions, carousels, Stories, repurposing |
| Edit and engage | Voice editing, comment drafts, reply triage, DM drafts |

The [instructions](instagram-strategist/SKILL.md) include photo and video reviews, brand positioning, and a pre-publication decision. Image rendering, video playback, browsing and private storage depend on the host. The skill has no built-in Instagram login or publishing integration. Keep all real analytics and voice notes outside the public project.

## Try the offline tools

Python 3.9+ with the standard library is enough. Run from the project root.

```sh
python3 tests/test_ig.py
printf '%s\n' 'Hey guys in this video' 'Save 3 hours on your first edit' | python3 instagram-strategist/scripts/ig.py hook
python3 instagram-strategist/scripts/ig.py audit < examples/posts.csv
```

The sample illustrates why the goal matters. One Reel reached 6× its typical views. The other earned a higher send rate, 3% versus 2%. For a sharing goal, try the second format again and compare results after the same number of days.

See [methods and CSV fields](instagram-strategist/references/methods.md) for inputs, assumptions and missing-data behavior. Hook scores are editing suggestions. They cannot predict virality. The English and Turkish dictionaries are deliberately small.

## Credits

An independent implementation inspired by [Maverick Maltin's Instagram Agent Skill](https://github.com/maverickmaltin/instagram-agent-skill) and [Jake Schincariol's original project](https://github.com/Jakeschincariol/instagram-agent-skill). It uses the same weighted hook scoring concept and relative-view approach with original rules, prompts and examples.
