# AI interview coach

Practise for an oral exam or job interview about AI. Open this folder in an AI coding tool that reads
`AGENTS.md` (Codex, Claude Code) and write **start an interview**. You get up to six questions in about
five minutes, one at a time and from easy to hard. Feedback comes at the end: strengths, incorrect answers,
gaps, a better wording, and the video minute to review. The next interview starts with your weak topics.

| Part | What it does |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Tell the AI what the folder is for and when to start |
| `.agents/skills/interview/` | The interview procedure and the grading rules |
| `coach.py` | Picks questions, keeps the time, saves results. Plain Python, nothing to install |
| `knowledge/notes/` | One short note per topic, with video times |
| `knowledge/bank.json` | 132 questions with key ideas and model answers |
| `fetch_transcripts.py` | Gets the full transcripts from YouTube to your own machine (needs yt-dlp) |
| `site/` | The website version: two questions, then feedback |
| `tests/` | 99 prepared answers that check the grading |

The course *AI Capabilities and Limitations* (Anthropic, on Coursera) is on the reading list but is not
part of the knowledge base.

The transcripts are not in the repo because they belong to the people who made the videos.

## Does it grade correctly?
For each of 33 topics there is one right answer, one with a planted mistake and one with a key idea missing.
GPT-6 Luna (used by the website) judged 98 of 99 as intended. Claude Sonnet 5.6 judged 99 of 99.
The prepared answers were written by AI and are cleaner than real speech, so expect more errors in practice.
