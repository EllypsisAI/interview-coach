# Post-training and the assistant

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- Post-training is the stage that turns a base model into an assistant that answers questions. [1:00:23]
- The assistant's behaviour is not written as code; it is learned from example conversations. [1:02:12]
- People called labelers write ideal answers, and the model is trained to imitate them. [1:02:56]
- The labelers follow the company's instructions, which ask for helpful, truthful and harmless answers. [1:11:52]
- The training method is the same as before, but the web pages are replaced by conversations. [1:04:21]
- An ordinary answer is best seen as an imitation of what a skilled labeler would have written. [1:17:32]
- Outside the video: he describes this stage as short and cheap, but today post-training, with reinforcement learning, can take a large share of the computing. [1:04:01]

## Common mistakes

- **Wrong:** Programmers write rules in code for how the assistant should answer. **Right:** It learns its behaviour from many example conversations. [1:02:12]
- **Wrong:** Asked for a top five, the model researches the options and ranks them. **Right:** Without a search tool, it writes the kind of list a labeler would probably have written. [1:18:56]
- **Wrong:** People write every training answer from scratch. **Right:** Today a language model often writes a draft and people edit it. [1:15:25]
