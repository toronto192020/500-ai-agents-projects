# Quick Start Guide

Get your AI Agent API up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (get one at https://platform.openai.com)
- Optional: Notion API key, Anthropic API key

## Step 1: Installation

```bash
# Navigate to the api_builder directory
cd api_builder

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
```

## Step 2: Configure API Keys

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=sk-your-key-here
API_KEY=your-secure-api-key-for-authentication
```

## Step 3: Generate Your First Agent

```bash
# Generate a chatbot agent
python generate_agent.py --type chatbot --name my-assistant

# Or generate a research agent
python generate_agent.py --type research --name researcher

# Or generate a Notion agent
python generate_agent.py --type notion --name notion-bot
```

## Step 4: Start the API Server

```bash
python run_server.py
```

The server will start on `http://localhost:8000`

## Step 5: Test Your API

### Using the Interactive Docs

Visit `http://localhost:8000/docs` in your browser for interactive API documentation.

### Using curl

```bash
# List available agents
curl -X GET "http://localhost:8000/api/agents" \
  -H "X-API-Key: your-api-key"

# Chat with an agent
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "message": "Hello, how can you help me?",
    "agent_name": "my-assistant"
  }'
```

### Using Python

```python
import requests

url = "http://localhost:8000/api/chat"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "your-api-key"
}
data = {
    "message": "What can you do?",
    "agent_name": "my-assistant"
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

## Common Use Cases

### 1. Notion-Powered Knowledge Base

```bash
# Set up Notion integration
export NOTION_API_KEY=your_notion_key
export NOTION_DATABASE_ID=your_database_id

# Generate Notion agent
python generate_agent.py --type notion --name knowledge-base
```

### 2. Research Assistant

```bash
# Generate research agent
python generate_agent.py --type research --name researcher

# The agent will have web search and analysis capabilities
```

### 3. Custom Workflow Agent

```bash
# Generate workflow agent
python generate_agent.py --type workflow --name task-automator

# Customize the workflow in agents/task_automator.py
```

## Next Steps

1. **Customize Your Agents**: Edit the generated agent files in `agents/`
2. **Add More Integrations**: Check `integrations/` for Notion, ChatGPT examples
3. **Deploy**: Use Docker, Vercel, or your preferred hosting platform
4. **Monitor**: Check logs in `logs/` directory

## Troubleshooting

### "OPENAI_API_KEY not found"
- Make sure you've created `.env` file
- Ensure the API key is correctly set in `.env`
- Restart the server after changing `.env`

### "No agents available"
- Generate at least one agent using `generate_agent.py`
- Check that the agent config file exists in `agents/`
- Ensure the agent is enabled in its config YAML file

### "Invalid API key" (401 error)
- Set `API_KEY` in your `.env` file
- Use the same key in the `X-API-Key` header when making requests

## Resources

- [Full Documentation](README.md)
- [API Reference](http://localhost:8000/docs) (when server is running)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Notion API Docs](https://developers.notion.com)

Happy building! 🚀
