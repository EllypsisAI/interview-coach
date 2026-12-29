# Training, inference and base models

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- The network gives every possible token a probability of being the next one. [17:21]
- In training, the network is adjusted a little each time so that the correct next token becomes more likely. [18:46]
- Parameters, also called weights, are like adjustable knobs, and training is the search for settings that fit the training text. [21:39]
- Loss is one number that shows how well the network predicts, and lower is better. [35:46]
- Inference means using the trained model to generate new text. [26:11]
- The next token is drawn by chance from the probabilities, so the same prompt can give different answers. [48:58]
- Pre-training produces a base model, which continues internet-style text and is not yet an assistant. [43:21]

## Common mistakes

- **Wrong:** The model keeps training on my messages while we chat. **Right:** When you use it, the parameters are fixed; only the text in the current conversation changes. [3:13:33]
- **Wrong:** A base model is just a smaller ChatGPT. **Right:** A base model of any size only continues text; it needs more training to become an assistant. [43:41]
- **Wrong:** The model stores web pages and looks them up when asked. **Right:** It keeps a rough, compressed memory in its parameters, although it can sometimes recite pages it saw many times. [51:27]
