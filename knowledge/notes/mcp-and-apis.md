# MCP and APIs

Source: [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY). Times in brackets.

## Key points

- MCP, the Model Context Protocol, is an open standard from Anthropic, introduced in late 2024, for connecting AI applications to outside data and tools. [0:00]
- The AI application is the host, and it runs clients that each connect to a server offering something like a database or an email system. [1:34]
- An MCP server can offer tools, which are actions; resources, which are read-only data; and prompt templates. [4:01]
- An API is a general set of rules for how one system asks another for data or a service, without needing to know how the other works inside. [5:52]
- MCP lets an AI ask a server what it can do while running, whereas a developer normally has to update the client when a traditional API gets new functions. [10:03]
- All MCP servers follow the same pattern, while each API has its own addresses, formats and login method. [11:11]
- MCP does not replace APIs: many MCP servers are a layer on top of an existing API. [11:55]

## Common mistakes

- **Wrong:** MCP replaces APIs. **Right:** They are layers: an MCP server often calls a normal API behind the scenes. [12:22]
- **Wrong:** MCP is an AI model that fetches data. **Right:** MCP is a shared standard for the connection; the AI application uses it to reach servers. [0:27]
- **Wrong:** An MCP resource and an MCP tool are the same thing. **Right:** A tool is an action the AI can call; a resource is read-only data it can fetch. [4:43]
