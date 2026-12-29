# AI agents

Source: [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI). Times in brackets.

## Key points

- A model on its own knows only what it was trained on, and adapting it takes data and resources. [0:26]
- A compound AI system builds other parts around the model, such as a database search, so it can answer questions the model alone would get wrong. [2:33]
- In many such systems a person has programmed a fixed path, so a question outside that path fails. [4:23]
- The approach becomes agentic when a language model is put in charge of deciding the steps. [5:55]
- Agents have three main abilities: they reason about a plan, act by using tools, and use memory. [6:19]
- In the ReAct pattern the agent plans, acts, looks at the result, and changes the plan if the result does not answer the question. [8:37]
- A fixed path is more efficient for narrow, well-defined tasks, while an agent fits complex and varied ones, usually with a person still involved. [11:24]

## Common mistakes

- **Wrong:** Any system that connects a language model to a database is an agent. **Right:** If a person programmed the path, it is a compound system with fixed logic; in an agent the model decides the steps. [4:49]
- **Wrong:** An agent is always better than a fixed program. **Right:** For narrow tasks a fixed path is more efficient, because an agent may loop when it does not need to. [11:24]
- **Wrong:** Agents no longer need people to check them. **Right:** In most cases a person stays in the loop while accuracy improves. [11:50]
