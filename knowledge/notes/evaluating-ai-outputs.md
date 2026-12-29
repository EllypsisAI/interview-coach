# Evaluating AI outputs (LLM as a judge)

Source: [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y). Times in brackets.

## Key points

- LLM as a judge means using one language model to assess text written by a language model, because checking hundreds of outputs by hand is slow. [0:00]
- In direct assessment you write a rubric (fixed criteria) and the judge rates each output against it on its own. [1:04]
- In pairwise comparison the judge picks the better of two outputs, and many such picks can be turned into a ranking. [1:25]
- An AI judge is flexible: you can adjust the criteria as you see more outputs. [2:47]
- Older measures count matching words against a reference answer, while an AI judge can assess things like natural tone without one. [3:29]
- AI judges have biases: they can favour a certain position, longer text or text they wrote themselves. [3:50]
- You can test for position bias by swapping the order of the two outputs and seeing whether the verdict changes. [5:14]

## Common mistakes

- **Wrong:** An AI judge is neutral because it is a machine. **Right:** It has its own biases, for example towards longer answers or its own writing, so its verdicts need checking. [3:50]
- **Wrong:** If the judge prefers the longer answer, that answer must be better. **Right:** Judges can mistake length for quality, even when the long text repeats itself or drifts off topic. [4:33]
- **Wrong:** The winner of a pairwise comparison is a good output. **Right:** It is only better than the other one; both could be poor, because no separate grade is given. [1:25]
