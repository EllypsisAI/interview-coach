# Retrieval-augmented generation (RAG)

Source: [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M). Times in brackets.

## Key points

- Language models have two typical problems: they give answers without a source, and their knowledge can be out of date. [1:35]
- RAG adds a content store, so the model does not depend only on what it learned in training. [2:46]
- The prompt then has three parts: an instruction, the retrieved content and the user's question. [4:13]
- When something changes, you update the content store and do not have to retrain the model. [4:35]
- Since the answer builds on retrieved sources, the model can show evidence and is less likely to make things up. [4:57]
- RAG depends on the retriever: if it finds poor material, a question that could be answered may get no answer. [5:41]
- Outside the video: the figure of 146 moons for Saturn is out of date, as many more were confirmed in 2025, but Saturn still has the most. [1:35]

## Common mistakes

- **Wrong:** RAG trains the model on your documents. **Right:** The documents stay in a content store, and relevant parts are put into the prompt when someone asks. [4:35]
- **Wrong:** With RAG the answer is always right. **Right:** The answer is only as good as what the retriever finds. [5:41]
- **Wrong:** RAG always searches the internet. **Right:** The content store can also be a closed collection, such as a company's own policies. [3:07]
