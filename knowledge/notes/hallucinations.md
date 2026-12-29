# Hallucinations

Source: [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0). Times in brackets.

## Key points

- A hallucination is output that does not fit the facts or the context, from a small inconsistency to something entirely made up. [1:29]
- Hallucinations come in types: the model can contradict itself, the prompt or known facts, or add something irrelevant. [1:55]
- Training data can contain errors and never covers every topic, and the model generalises from it without being able to check whether it is right. [4:15]
- The way text is generated involves trade-offs, for example between being accurate and being novel. [5:01]
- Unclear, missing or contradictory information in the prompt can mislead the model, and this is a cause the user can fix. [5:29]
- Users can lower the risk with specific prompts, a lower temperature (less randomness) and several examples of the output they want. [7:43]
- Outside the video: 'shot' counts the examples inside a prompt, not the number of prompts, so a prompt with no examples is called zero-shot. [8:06]

## Common mistakes

- **Wrong:** If the answer sounds fluent and confident, it is probably correct. **Right:** Models can write believable text that is simply made up. [1:06]
- **Wrong:** Hallucinations only happen because the training data has errors. **Right:** Even fully reliable data has gaps, and the generation method and an unclear prompt also play a part. [4:15]
- **Wrong:** Setting the temperature low removes hallucinations. **Right:** A low temperature makes answers less random and lowers the risk, but the model can still be wrong. [7:43]
