# Training data

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- Building a model starts with pre-training, and its first step is collecting text from the internet. [1:04]
- Developers want a lot of text that is both good and varied, because the variety gives the model broad knowledge. [1:47]
- Much of the raw material comes from Common Crawl, an organisation that has been saving public web pages since 2007. [2:50]
- Whole websites are removed before training, for example spam, malware, marketing, racist and adult sites. [3:54]
- The developer chooses the language mix, and a model that has seen little of a language will be weak in it. [5:17]
- Facts that appear often in the training text are more likely to be remembered correctly than rare ones. [51:07]
- Training data stops at a certain date, so the model has not learned about anything that happened later. [54:16]

## Common mistakes

- **Wrong:** The model is trained on the whole internet exactly as it is. **Right:** The web text is filtered hard first; the example data set ends up at about 44 terabytes. [2:29]
- **Wrong:** A model knows every country and language equally well. **Right:** It is weaker where its training data had little text, and the developer decides which languages to keep. [5:17]
- **Wrong:** The model's trained knowledge is always up to date. **Right:** It ends at the cutoff date of the training data; after that the model can only guess unless it is given newer information. [54:38]
