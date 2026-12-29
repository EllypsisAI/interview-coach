# Probabilistic versus deterministic outcomes

Source: [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4). Times in brackets.

## Key points

- A business rule is written by a person and pairs conditions with an action, such as approving a refund when the order is recent and not a final sale. [1:05]
- An AI agent gets a goal, some context and a set of tools, and works out the steps for itself. [1:28]
- Business rules are deterministic: the same input always produces the same output. [2:57]
- Agents are probabilistic: the language model picks from several likely answers, so repeating a request can give a different decision. [3:45]
- Rules suit clear decisions on structured data, and in regulated work the rule that fired is also the explanation an auditor needs. [4:27]
- Agents suit messy input, cases nobody foresaw, and decisions that depend on judging the situation. [5:13]
- Many real systems combine them: rules settle the clear cases, an agent takes the unclear ones, and fixed guardrails send high-stakes recommendations to a person. [6:03]

## Common mistakes

- **Wrong:** AI agents have replaced business rules. **Right:** Both still have a place, and they often work best together in one process. [9:51]
- **Wrong:** If an agent approves a request once, it will approve the identical request every time. **Right:** The agent chooses among likely answers, so a second run can end differently. [3:45]
- **Wrong:** In a combined system the agent should look at every request first. **Right:** Rules go first because they are quick and cheap; only cases they cannot settle go to the agent. [6:52]
