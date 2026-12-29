# Context windows

Source: [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM). Times in brackets.

## Key points

- The context window is the model's working memory, and it limits how long a conversation can get before earlier details are lost. [0:00]
- When a conversation outgrows the window, the model no longer sees the early parts and has to guess, which can lead to hallucinations. [2:18]
- Context windows are measured in tokens, and a token can be a character, part of a word, a whole word or a short phrase. [3:46]
- The window is shared by more than the chat: hidden system instructions, attached documents, code and retrieved text also take up space. [8:22]
- Longer input is expensive, because twice as many tokens needs about four times the processing power. [9:10]
- Models use information best when it is near the start or the end of a long input, and do worse with what is in the middle. [9:59]
- Outside the video: 128,000 tokens is no longer a large window, as several leading models now take around a million tokens. [6:54]

## Common mistakes

- **Wrong:** The model remembers everything said in a chat, however long it gets. **Right:** Once the chat is longer than the window, the earliest parts are no longer available to it. [1:56]
- **Wrong:** One token is always one word. **Right:** A token can also be a single character or part of a word, and a word is often more than one token. [3:46]
- **Wrong:** A bigger context window is always better. **Right:** Long inputs cost more, can make the model overlook details, and give harmful hidden instructions more room. [10:22]
