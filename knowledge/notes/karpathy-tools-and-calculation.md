# Tools and calculation

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). Times in brackets.

## Key points

- To use a tool, the model writes a special signal, and the program around it pauses the text and runs the search. [1:34:30]
- The search result is placed in the context window, where the model can use it directly. [1:35:12]
- The model does only a small and roughly fixed amount of computation for each token. [1:49:54]
- Working in steps spreads a calculation over many tokens, so each step is easy. [1:52:19]
- If the model gives the answer first, the explanation after it only defends an answer already chosen. [1:51:37]
- The model's mental arithmetic can go wrong at any step, especially with large numbers. [1:56:11]
- Code is more reliable for sums, because a real program does the calculation. [1:56:53]

## Common mistakes

- **Wrong:** If the model explains its total clearly, the total is right. **Right:** The explanation can be written to fit an answer that was only guessed. [1:51:37]
- **Wrong:** When the model uses code, it still does the sum in its head. **Right:** It writes the program, but a separate part of the computer runs it and returns the result. [1:57:34]
- **Wrong:** Asking for only the final number gives a more accurate answer. **Right:** It forces the whole calculation into one step, which failed when the numbers got bigger. [1:54:45]
