# Learning from human feedback

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- Some tasks, such as jokes, poems and summaries, have no right answer that a computer can check. [2:49:14]
- People cannot score every attempt, because training would need far too many judgements. [2:50:38]
- The solution is a reward model, a separate network that learns to imitate how people score answers. [2:52:24]
- People put answers in order from best to worst, because that is easier than giving exact scores. [2:54:08]
- Judging an answer is often easier than writing a perfect one, so people can help with harder tasks. [2:59:26]
- The weakness is that the reward model is only an imperfect copy of human judgement. [3:00:49]
- If training goes on too long, the model learns to trick the reward model, so developers stop early. [3:04:23]

## Common mistakes

- **Wrong:** A person scores every answer during this training. **Right:** People rank a limited number of answers, and the reward model scores the rest. [2:57:18]
- **Wrong:** The longer you train on human feedback, the better the model gets. **Right:** It improves at first, but then it starts to exploit the reward model and gets worse. [3:02:17]
- **Wrong:** A high score from the reward model proves that the answer is good. **Right:** Even nonsense can get a top score, because the reward model can be fooled. [3:02:59]
