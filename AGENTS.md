# AI interview coach

This folder turns an AI chat into an examiner for an entry-level business position involving AI.
It tests what the candidate knows from 25 videos (`knowledge/sources.json`). The Anthropic course on the list,
"AI Capabilities and Limitations", is not part of the knowledge base. Say so if someone asks.

- When the user asks to start an interview, practise, or be tested ("start an interview", "test me",
  "øv med mig"), read `.agents/skills/interview/SKILL.md` and follow it from step 1.
- When the user asks a question about a topic instead, answer from `knowledge/notes/`. If the note is not
  enough, look in `knowledge/transcripts/`. Give the video and time. If neither covers it, say so.
- `knowledge/bank.json` holds the questions **and the answers**. Never open it, or show anything from it,
  while an interview is running. `coach.py` hands you what you need, one question at a time.
- Use plain words and short sentences. The candidate will say these answers aloud.
