# AI agent memory

Source: [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo). Times in brackets.

## Key points

- A Princeton framework called CoALA describes four types of agent memory: working, semantic, procedural and episodic. [1:47]
- Working memory is the context window: everything the model can see now, limited in size and gone when the session ends. [2:09]
- Semantic memory holds facts, rules and conventions, sometimes in a database but often just in simple text files. [3:19]
- Procedural memory is knowing how to do a task, for example through skill files with step-by-step instructions. [4:47]
- Episodic memory keeps short, useful lessons from earlier sessions, which usually works better than saving every conversation in full. [7:12]
- Episodic memory is the hardest to get right, because someone must decide what to delete and when information is out of date. [7:59]
- Not every agent needs all four types: a simple routing bot may manage with working memory, while a coding agent probably needs all of them. [8:22]

## Common mistakes

- **Wrong:** A larger context window solves the memory problem. **Right:** It is still limited, and performance drops when too much is put into it. [2:55]
- **Wrong:** Semantic and episodic memory are the same. **Right:** Semantic memory is general facts and rules; episodic memory is what happened in earlier interactions. [6:25]
- **Wrong:** Every agent needs all four types of memory. **Right:** It depends on the task; a simple agent may need only one or two. [8:22]
