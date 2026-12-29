# Reasoning models

Source: [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4). Times in brackets.

## Key points

- A reasoning model still produces its answer one token (a small piece of text) at a time, just like an ordinary large language model. [0:26]
- The difference is that it first makes a plan, compares options and checks its work before it answers. [0:46]
- It usually starts as an ordinary pre-trained model and is then tuned on logic, maths and coding problems that come with worked solutions. [2:40]
- Reinforcement learning then rewards good reasoning steps, judged either by people or by smaller judging models. [3:47]
- In distillation, a stronger teacher model writes out its reasoning and a smaller or newer model is trained on it. [4:27]
- Thinking time can be set per question when the model is used: a lot for a hard problem, little for a simple one. [5:19]
- More thinking costs more computing power and a longer wait, in the hope of a more accurate answer. [6:06]

## Common mistakes

- **Wrong:** A reasoning model has stopped predicting tokens and works in a completely different way. **Right:** It still predicts tokens; it just works through the problem before it gives the final answer. [0:26]
- **Wrong:** A reasoning model is always the better choice. **Right:** For quick, simple jobs a regular or smaller model is cheaper and faster and usually good enough. [7:13]
- **Wrong:** When the model thinks longer about my question, it is being trained. **Right:** Training happened earlier; thinking time is just extra computing spent on that one question. [5:19]
