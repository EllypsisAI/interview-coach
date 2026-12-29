# Explainable AI

Source: [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko). Times in brackets.

## Key points

- Many AI models are black boxes: even the people who built them can't fully say why they gave a particular result. [1:12]
- Explainable AI is a set of methods that help people understand how a model reached its result, so they can decide whether to trust it. [1:56]
- It has three parts: prediction accuracy and traceability on the technical side, and decision understanding on the human side. [2:19]
- A dashboard can show which factors led to a decision, how much each one counted and what small change would have given another result. [4:17]
- It also helps to monitor a model, because results can get worse when live data differs from the training data; this is called drift. [5:03]
- Explanations help a company meet regulation and let people affected by a decision challenge it. [6:39]
- Outside the video: LIME, which the video lists under accuracy, does not measure accuracy; it estimates which inputs drove one prediction, while accuracy should be checked on data the model was not trained on. [3:08]

## Common mistakes

- **Wrong:** The engineers who built the model can always explain its decisions. **Right:** With a black-box model, even its builders often can't say exactly why it gave one specific result. [1:12]
- **Wrong:** If the AI can explain its decision, the decision must be right. **Right:** An explanation shows what drove the result; it can just as well reveal that the model used a poor reason. [5:03]
- **Wrong:** Drift means that someone has changed the model. **Right:** The model can stay the same; what changes is the live data, which no longer looks like the training data. [5:03]
