# Agent skills

Source: [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q). Times in brackets.

## Key points

- Language models know many facts but lack procedural knowledge, meaning how a specific job is done step by step. [0:24]
- A skill is a folder with a text file called skill.md, which holds the instructions for one kind of job. [1:34]
- The file must have a name and a description, and the description tells the agent when to use the skill. [2:21]
- Skills load in stages: first only names and descriptions, then the full instructions when a task matches, and extra files only when needed. [4:34]
- MCP gives an agent access to tools, retrieval gives it facts, and a skill tells it how and when to do something. [6:47]
- Skills are plain files, so they are easy to update, keep in versions and move between platforms. [7:58]
- Public skills can contain hidden malware or harmful instructions, so review a skill before installing it, like any other software. [10:50]

## Common mistakes

- **Wrong:** Installing a skill retrains the model. **Right:** A skill is a file the agent reads when needed; changing the model's weights is fine-tuning. [7:32]
- **Wrong:** The agent reads every skill in full when it starts. **Right:** It reads only names and descriptions at first, and opens the full instructions when a task matches. [4:58]
- **Wrong:** A skill is only text, so installing one is always safe. **Right:** Skills can include scripts that run on your computer, so they need checking first. [10:29]
