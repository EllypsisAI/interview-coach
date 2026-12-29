# Word embeddings

Source: [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4). Times in brackets.

## Key points

- A word embedding represents a word as a list of numbers, called a vector, that captures its meaning and how it relates to other words. [0:00]
- Words are turned into numbers because most machine learning methods cannot work with raw text. [0:20]
- A model is trained to predict words from their context, and as a result words with similar meanings end up close together. [2:37]
- TF-IDF is a frequency-based method that scores a word high when it is common in one document but rare in the others. [4:47]
- Word2vec learns from the words right around each word, while GloVe uses how often words appear together across all the text. [6:43]
- Traditional embeddings give each word one fixed vector, while transformer models give it a vector that changes with the context. [7:25]
- Outside the video: opposites such as happy and sad often get quite similar vectors in real models, because they are used in similar sentences. [3:20]

## Common mistakes

- **Wrong:** An embedding is just an ID number for a word. **Right:** It is a vector, usually with hundreds of numbers, and its position says something about the meaning. [3:42]
- **Wrong:** A word always has the same embedding. **Right:** That holds for traditional embeddings, but in transformer models the vector depends on the sentence. [7:25]
- **Wrong:** TF-IDF gives the highest score to the most common words. **Right:** Words that are common in all documents, like 'the', get a low score. [5:09]
