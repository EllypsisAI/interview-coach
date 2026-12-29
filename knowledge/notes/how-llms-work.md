# How LLMs work

Source: [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ). Times in brackets.

## Key points

- A foundation model learns general patterns from huge amounts of unlabelled data, and an LLM is a foundation model for text and text-like things such as code. [0:49]
- Parameters are the internal values a model adjusts while it learns, and more of them lets the model be more complex. [1:51]
- An LLM can be broken down into three parts: the data, the architecture and the training. [2:20]
- The transformer architecture reads each word in relation to all the other words, which is how it picks up context. [3:07]
- In training the model guesses the next word, sees how far off it was, and adjusts its parameters to do better next time. [3:29]
- Fine-tuning trains the general model further on a smaller, specific dataset so it gets better at one task. [3:50]
- Outside the video: the 45 terabytes given for GPT-3 was the raw web text before filtering, and the text it was really trained on was far smaller. [1:51]

## Common mistakes

- **Wrong:** The model looks up the answer in its stored training texts. **Right:** It produces likely next words using the parameters it tuned during training. [3:29]
- **Wrong:** Fine-tuning just means writing a better prompt. **Right:** Fine-tuning is extra training on a smaller, specific dataset, so the model itself changes. [3:50]
- **Wrong:** Foundation model and LLM mean exactly the same thing. **Right:** An LLM is one type of foundation model, the type used for text and code. [0:49]
