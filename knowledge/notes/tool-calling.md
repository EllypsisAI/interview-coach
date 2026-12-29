# Tool calling

Source: [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k). Times in brackets.

## Key points

- Tool calling connects a language model to live data and outside systems, such as databases and APIs. [0:00]
- The application sends the user's message together with a list of available tools, and the model recommends which tool to call. [0:23]
- In the traditional setup the application runs the tool, not the model, and sends the result back so the model can continue or answer. [0:46]
- Each tool definition has a name, a description of what it does and when to use it, and the input it needs. [1:08]
- The model can make mistakes here, for example by inventing facts or producing a wrong tool call. [2:44]
- In embedded tool calling, a library between the application and the model holds the tool definitions, runs the tools and retries failed calls. [3:04]
- Outside the video: the speaker says embedded tool calling stops hallucination, but a library only handles running and retrying calls; the model can still pick the wrong tool or misstate the result. [4:18]

## Common mistakes

- **Wrong:** The language model runs the tool itself. **Right:** The model only says which tool to call and with what input; the application or a library runs it. [0:46]
- **Wrong:** The model knows by itself which tools exist. **Right:** The application must send it a list of tools with names, descriptions and inputs. [1:08]
- **Wrong:** With embedded tool calling, answers can no longer be wrong. **Right:** The library runs and retries calls, which helps with execution, but the model's choices and wording still need checking. [4:18]
