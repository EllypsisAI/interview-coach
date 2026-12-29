# Prompt versus context engineering

Source: [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8). Times in brackets.

## Key points

- Prompt engineering is the craft of wording the input to a language model, including instructions, examples and format. [0:00]
- Context engineering is wider: it assembles everything the model sees when it answers, such as documents, memory and tools as well as the prompt. [0:21]
- Common prompt techniques are giving the model a role, showing a few examples, asking for step-by-step reasoning and setting limits. [2:30]
- An agent's context needs memory: short-term memory keeps a long conversation manageable, and long-term memory brings back things like preferences and earlier trips. [4:18]
- State management keeps track of where the agent is in a task with several steps, for example whether the flight is already booked. [4:38]
- Retrieval finds the parts of a document that matter for the task and passes on only those, not the whole document. [5:22]
- Prompt engineering is one part of context engineering, because a fixed instruction can be filled with current information while the system runs. [6:26]

## Common mistakes

- **Wrong:** Context engineering just means writing a longer, more detailed prompt. **Right:** It means building the system that supplies the right documents, memory, state and tools around the prompt. [2:08]
- **Wrong:** Context engineering makes prompt engineering unnecessary. **Right:** Good prompting is still needed; it sits inside context engineering. [6:26]
- **Wrong:** Good retrieval gives the model the entire policy document. **Right:** It passes on only the sections and exceptions that matter for this task. [5:43]
