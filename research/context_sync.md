# Cross-Platform Context Sync Research

## Capture Strategies
1. **Direct API**: If the tool (e.g., OpenAI, Anthropic) provides APIs for history.
2. **MCP Hooks**: For tools supporting MCP, intercept tool calls and responses.
3. **Session Export Interception**: Capture exports (like ChatGPT JSON/HTML exports).
4. **Browser Fallback**: Playwright for scraping if no other method exists.
5. **Proxy/Middleware**: Intercepting traffic between the agent and the LLM.

## Sync Flow
- **GitMind** listens for events -> **Capture Engine** parses interactions -> **Memory Manager** stores as entities/relations -> **Injection Engine** provides context to the next tool.
- **User Profile** evolves based on captured patterns (decisions made, preferred stacks).
