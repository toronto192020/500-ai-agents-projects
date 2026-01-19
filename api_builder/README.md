# AI Agent API Builder

A comprehensive framework for quickly building and deploying AI agent APIs from your tools, Notion databases, ChatGPT prompts, and other resources.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Generate a new agent API
python generate_agent.py --type chatbot --name my-assistant

# Run the API server
python run_server.py
```

## Features

- 🚀 **Quick API Generation**: Generate REST APIs for AI agents in seconds
- 🔌 **Multi-Integration**: Connect to Notion, ChatGPT, Genspark, and more
- 📊 **Built-in Analytics**: Track usage, performance, and costs
- 🔒 **Security**: API key management, rate limiting, and authentication
- 📝 **Auto Documentation**: Swagger/OpenAPI docs generated automatically
- 🎯 **Templates**: Pre-built templates for common agent patterns

## Supported Agent Types

1. **Chatbot Agents** - Conversational AI assistants
2. **Research Agents** - Web search and analysis
3. **Data Agents** - Database query and analysis
4. **Workflow Agents** - Multi-step task automation
5. **Notion Agents** - Notion database integration
6. **Custom Agents** - Build your own from scratch

## API Integrations

- OpenAI (ChatGPT, GPT-4)
- Anthropic (Claude)
- Notion API
- Google Search
- Web Scraping
- Database Connectors (PostgreSQL, MongoDB, etc.)

## Project Structure

```
api_builder/
├── agents/              # Agent implementations
├── templates/           # Agent templates
├── integrations/        # Third-party integrations
├── utils/              # Utility functions
├── config/             # Configuration files
├── tests/              # Test suites
└── examples/           # Example implementations
```

## Environment Variables

```env
# OpenAI
OPENAI_API_KEY=your_openai_key

# Anthropic
ANTHROPIC_API_KEY=your_anthropic_key

# Notion
NOTION_API_KEY=your_notion_key
NOTION_DATABASE_ID=your_database_id

# Server
API_PORT=8000
API_HOST=0.0.0.0
API_KEY=your_api_key

# Optional
GENSPARK_API_KEY=your_genspark_key
TAVILY_API_KEY=your_tavily_key
```

## Usage Examples

### 1. Create a Notion-Powered Chatbot

```python
from api_builder import NotionAgent, APIServer

agent = NotionAgent(
    name="notion-assistant",
    database_id="your_database_id",
    model="gpt-4"
)

server = APIServer()
server.add_agent(agent)
server.run()
```

### 2. Create a Research Agent

```python
from api_builder import ResearchAgent, APIServer

agent = ResearchAgent(
    name="research-assistant",
    tools=["web_search", "scraper", "summarizer"],
    model="gpt-4"
)

server = APIServer()
server.add_agent(agent)
server.run()
```

### 3. Create a Custom Workflow Agent

```python
from api_builder import WorkflowAgent, APIServer

agent = WorkflowAgent(
    name="workflow-assistant",
    steps=[
        {"type": "search", "query": "{user_input}"},
        {"type": "analyze", "data": "{search_results}"},
        {"type": "summarize", "content": "{analysis}"}
    ],
    model="gpt-4"
)

server = APIServer()
server.add_agent(agent)
server.run()
```

## API Endpoints

Once running, your API will have these endpoints:

- `POST /api/chat` - Send messages to the agent
- `GET /api/agents` - List all available agents
- `GET /api/agents/{name}` - Get agent details
- `POST /api/agents/{name}/invoke` - Invoke a specific agent
- `GET /api/health` - Health check
- `GET /docs` - Interactive API documentation

## Testing

```bash
# Run all tests
pytest

# Run specific test
pytest tests/test_agents.py

# Test with coverage
pytest --cov=api_builder
```

## Deployment

### Local Development
```bash
python run_server.py
```

### Docker
```bash
docker build -t ai-agent-api .
docker run -p 8000:8000 ai-agent-api
```

### Vercel/Serverless
```bash
vercel deploy
```

## Contributing

See [CONTRIBUTION.md](../CONTRIBUTION.md) for guidelines.

## License

MIT License - see [LICENSE](../LICENSE)
