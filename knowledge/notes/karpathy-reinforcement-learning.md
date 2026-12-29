# Reinforcement learning

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- Reinforcement learning is like doing the practice problems in a textbook. [2:13:19]
- The model tries many solutions, the results are checked, and it is trained to do more of what worked. [2:25:16]
- The training examples are the model's own successful attempts and not solutions written by experts. [2:23:28]
- Through this training, models learned to recheck steps and try other approaches, which nobody had programmed. [2:31:39]
- Copying experts stops near the human level, but in the game of Go reinforcement learning went beyond the best players. [2:44:18]
- It works best where an answer can easily be checked, as in maths. [2:48:32]
- Outside the video: he calls reasoning models experimental, but they are now standard, and Anthropic offers them too. [2:41:49]

## Common mistakes

- **Wrong:** In reinforcement learning, experts write solutions for the model to copy. **Right:** That is supervised fine-tuning; here the model learns from its own attempts that worked. [2:23:28]
- **Wrong:** Reasoning models think in steps because programmers wrote those steps. **Right:** The behaviour appeared in training because it led to more correct answers. [2:31:39]
- **Wrong:** A reasoning model is the best choice for every question. **Right:** It is useful for hard maths or code, but often unnecessary for a simple factual question. [2:40:25]
