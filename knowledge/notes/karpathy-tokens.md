# Tokens

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- Computers store text as bits, which are only zeros and ones, and that makes a very long sequence. [8:46]
- Eight bits together make a byte, which gives 256 possible symbols and a shorter sequence. [9:51]
- Byte pair encoding makes text shorter still by repeatedly turning a common pair of symbols into one new symbol. [11:17]
- Tokenization means turning text into these symbols, called tokens. [11:59]
- GPT-4 has a vocabulary of about 100,000 different tokens. [11:38]
- The model sees tokens and not single letters, so simple spelling tasks can go wrong. [2:01:24]
- Counting is also hard for a model, because it tries to do the whole count in one small step. [1:58:36]

## Common mistakes

- **Wrong:** A token is the same thing as a word. **Right:** A token is a chunk of text; it can be a whole word or only a part, and one long word can be several tokens. [2:02:05]
- **Wrong:** A token's number says how big or important it is. **Right:** The number is only a label, like an ID. [15:11]
- **Wrong:** Models miscount letters because they have not read enough text. **Right:** They see chunks and not letters, and they are also weak at counting. [2:04:12]
