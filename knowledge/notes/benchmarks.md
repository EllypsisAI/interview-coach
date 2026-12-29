# LLM benchmarks

Source: [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg). Times in brackets.

## Key points

- A benchmark is a standard test that gives language models a task, measures the results and turns them into a score you can compare. [0:00]
- Running one takes three steps: prepare the test data, run the model on it, and score the output against the expected answers. [0:43]
- Zero-shot, few-shot and fine-tuned describe how many worked examples the model gets before it is tested. [1:29]
- Several measures are usually combined, because one number seldom gives the full picture. [2:13]
- A benchmark can miss unusual cases, so it may not match the exact problem you want to solve. [5:09]
- A model can be fitted too closely to a benchmark, and once models reach the top score the test has to be replaced. [5:32]
- Outside the video: accuracy and recall are shares, not counts; recall is the share of all real positives that the model finds, and for perplexity a lower number is better. [1:52]

## Common mistakes

- **Wrong:** The model with the highest score is the best model for any job. **Right:** It is the best on that particular test; your own task may contain cases the test never covered. [5:09]
- **Wrong:** A high benchmark score proves the model will do well on new data. **Right:** The model may be fitted too closely to the test and still do worse on data it hasn't seen. [5:32]
- **Wrong:** Accuracy and recall are the same thing. **Right:** Accuracy is about how many of all answers are right; recall is about how many of the real positives, such as actual fraud cases, were found. [1:52]
