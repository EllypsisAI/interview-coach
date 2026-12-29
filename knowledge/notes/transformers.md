# Transformers

Source: [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s). Times in brackets.

## Key points

- A transformer is a model that turns one sequence into another, for example an English sentence into a French one. [1:04]
- The encoder works out which parts of the input matter to each other, and the decoder uses that context to produce the output. [2:50]
- The attention mechanism gives each word its context, so the model does not have to work through the text in order. [3:57]
- Older recurrent networks must go step by step, while transformers can work in parallel, which makes training much faster. [4:21]
- Transformers are first pre-trained on a large set of unlabelled data and then fine-tuned with supervised training. [3:36]
- Transformers are not only for language: they have also learned chess and image processing. [5:06]
- Outside the video: not every transformer has both parts, since GPT models, including the GPT-3 in the video, only use the decoder part. [1:48]

## Common mistakes

- **Wrong:** A transformer translates by swapping each word for its dictionary match. **Right:** Word order and expressions differ between languages, so it uses the context of the whole sentence. [2:30]
- **Wrong:** A transformer has to read a text strictly from the first word to the last. **Right:** Attention lets it look at the context across the sequence, so it does not depend on going in order. [3:57]
- **Wrong:** Because it works in parallel, a transformer writes its whole answer in one go. **Right:** It still predicts the next word of the output, one after another. [2:50]
