# Hallucinations: why, and what helps

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- A hallucination is when the model makes up information. [1:20:42]
- The example answers it learned from were confident, so it copies that confidence even when it does not know. [1:22:28]
- Without tools the model checks nothing; it only produces the most likely next words. [1:22:49]
- One fix is to test what the model does not know and add training examples where the right reply is that it doesn't know. [1:26:20]
- Another fix is to let the model look things up, for example with a web search. [1:32:21]
- What the model learned in training is like a vague memory, while the context window is its working memory. [1:39:43]
- A summary is usually better when you paste in the text, because the model does not have to remember it. [1:41:08]

## Common mistakes

- **Wrong:** A hallucination means the model is lying on purpose. **Right:** It does not know the answer and imitates what an answer normally looks like. [1:24:33]
- **Wrong:** A confident answer shows that the model knows. **Right:** The confident tone is copied from its training examples and says little about whether it is true. [1:22:28]
- **Wrong:** Newer models with search no longer hallucinate. **Right:** It has become better, but they can still make things up. [3:08:38]
