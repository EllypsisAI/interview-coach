# Prompt injection

Source: [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA). Times in brackets.

## Key points

- Prompt injection means feeding a language model text that makes it follow the attacker's instructions instead of its owner's. [1:27]
- In ordinary software the code and the user's input are kept apart, but a language model has no sharp line between instructions and input. [3:58]
- A jailbreak is a form of prompt injection that gets the model past its safety rules, often by asking it to play a role. [2:55]
- In an indirect injection the harmful instruction sits in a document, web page or other source the AI reads, so an innocent user can set it off. [5:20]
- The damage can include leaked customer data, wrong information, malware or an attacker taking control of the system. [6:28]
- No single fix is enough, so you combine defences such as minimal access rights, human approval of important actions and input filters. [7:35]
- Outside the video: the presenter says user input trains the system, but a prompt does not change the model's weights; it only steers the answers in that conversation. [4:18]

## Common mistakes

- **Wrong:** The attacker always has to type the prompt into the chat himself. **Right:** The instruction can also be hidden in a file or web page that the AI reads for an innocent user. [5:20]
- **Wrong:** Prompt injection means breaking into the program and changing its code. **Right:** The attacker only uses ordinary text; the model mistakes that text for instructions. [3:58]
- **Wrong:** A good input filter solves the problem. **Right:** A filter catches some attacks, but you also need limited access and human approval, because attackers keep finding new wordings. [10:15]
