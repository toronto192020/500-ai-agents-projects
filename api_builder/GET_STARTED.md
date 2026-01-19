# 🚀 Get Started - Build Your AI Agent APIs

This framework helps you quickly turn your Notion databases, ChatGPT prompts, and other tools into production-ready REST APIs.

## What You Can Build

✅ **Notion-Powered Chatbots** - Query and update Notion databases via chat  
✅ **Research Assistants** - Web search and analysis agents  
✅ **Data Analysts** - SQL query and data analysis agents  
✅ **Workflow Automators** - Multi-step task automation  
✅ **Custom Agents** - Build anything you can imagine  

## 5-Minute Quick Start

### 1. Install Dependencies

```bash
cd api_builder
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-actual-key-here
# API_KEY=choose-a-secure-password
```

### 3. Test Your Setup

```bash
python test_setup.py
```

This will verify:
- Python version (3.8+)
- Environment file exists
- API keys are configured
- Dependencies are installed
- Directories are created

### 4. Generate Your First Agent

```bash
# Create a simple chatbot
python generate_agent.py --type chatbot --name my-assistant
```

This creates:
- `agents/my_assistant.py` - The agent code
- `agents/my_assistant_config.yaml` - Configuration

### 5. Start the API Server

```bash
python run_server.py
```

Your API is now running at `http://localhost:8000`!

### 6. Test It Out

**Option A: Interactive Docs**
Visit `http://localhost:8000/docs` in your browser

**Option B: Command Line**
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{"message": "Hello!", "agent_name": "my-assistant"}'
```

**Option C: Python**
```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    headers={
        "Content-Type": "application/json",
        "X-API-Key": "your-api-key"
    },
    json={
        "message": "What can you help me with?",
        "agent_name": "my-assistant"
    }
)

print(response.json())
```

## Agent Types

### 1. Chatbot Agent
Simple conversational AI assistant

```bash
python generate_agent.py --type chatbot --name support-bot
```

### 2. Research Agent
Web search and analysis capabilities

```bash
python generate_agent.py --type research --name researcher
```

### 3. Notion Agent
Integrates with Notion databases

```bash
# First, set NOTION_API_KEY and NOTION_DATABASE_ID in .env
python generate_agent.py --type notion --name notion-assistant
```

### 4. Data Agent
SQL queries and data analysis

```bash
python generate_agent.py --type data --name data-analyst
```

### 5. Workflow Agent
Multi-step task automation

```bash
python generate_agent.py --type workflow --name task-automator
```

## Real-World Examples

### Example 1: Notion Knowledge Base Bot

```bash
# 1. Get your Notion API key from https://www.notion.so/my-integrations
# 2. Get your database ID from the database URL
# 3. Add to .env:
#    NOTION_API_KEY=secret_xxxxx
#    NOTION_DATABASE_ID=xxxxx

# 4. Generate the agent
python generate_agent.py --type notion --name knowledge-bot

# 5. Start the server
python run_server.py

# 6. Ask questions about your Notion database!
```

### Example 2: Research Assistant

```bash
# 1. Generate research agent
python generate_agent.py --type research --name researcher

# 2. Customize agents/researcher.py to add:
#    - Web search tools
#    - Scraping capabilities
#    - Summarization

# 3. Start server and use it!
```

### Example 3: Multi-Agent System

```bash
# Create multiple specialized agents
python generate_agent.py --type research --name researcher
python generate_agent.py --type chatbot --name writer
python generate_agent.py --type data --name analyst

# All agents run on the same API server
# Choose which agent to use via the agent_name parameter
```

## API Endpoints Reference

Once your server is running:

### List All Agents
```bash
GET /api/agents
Headers: X-API-Key: your-api-key
```

### Get Agent Info
```bash
GET /api/agents/{agent_name}
Headers: X-API-Key: your-api-key
```

### Chat with Agent
```bash
POST /api/chat
Headers: 
  Content-Type: application/json
  X-API-Key: your-api-key
Body:
{
  "message": "Your message here",
  "agent_name": "my-assistant",
  "session_id": "optional-session-id"
}
```

### Invoke Agent Directly
```bash
POST /api/agents/{agent_name}/invoke
Headers:
  Content-Type: application/json
  X-API-Key: your-api-key
Body:
{
  "message": "Your message",
  "context": {"key": "value"}
}
```

### Health Check
```bash
GET /health
```

## Customizing Your Agents

After generating an agent, you can customize it:

1. **Edit the agent file** (`agents/your_agent.py`)
   - Modify the system prompt
   - Add custom tools/functions
   - Change the model or parameters

2. **Edit the config** (`agents/your_agent_config.yaml`)
   - Enable/disable the agent
   - Change description
   - Update tools list

3. **Restart the server** to load changes

## Integrations

### Notion Integration

```python
from integrations.notion_integration import NotionIntegration

notion = NotionIntegration()
results = notion.query_database("your-database-id")
formatted = notion.format_database_results(results)
```

### ChatGPT Integration

```python
from integrations.chatgpt_integration import ChatGPTIntegration

chatgpt = ChatGPTIntegration()
response = chatgpt.chat([
    {"role": "user", "content": "Hello!"}
])
```

## Deployment

### Local Development
```bash
python run_server.py
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run_server.py"]
```

```bash
docker build -t my-ai-agents .
docker run -p 8000:8000 --env-file .env my-ai-agents
```

### Cloud Platforms

**Vercel/Serverless:**
- Add `vercel.json` configuration
- Deploy with `vercel deploy`

**AWS/GCP/Azure:**
- Use container services (ECS, Cloud Run, Container Apps)
- Or serverless functions (Lambda, Cloud Functions, Azure Functions)

## Troubleshooting

### "OPENAI_API_KEY not found"
- Create `.env` file from `.env.example`
- Add your actual OpenAI API key
- Restart the server

### "No agents available"
- Generate at least one agent with `generate_agent.py`
- Check that `agents/` directory has `.py` and `_config.yaml` files
- Ensure agent is enabled in config

### "Invalid API key" (401)
- Set `API_KEY` in `.env`
- Use the same key in `X-API-Key` header

### Import errors
- Run `pip install -r requirements.txt`
- Ensure you're in the correct directory
- Activate virtual environment if using one

## Next Steps

1. ✅ **Test the setup** - Run `python test_setup.py`
2. 🤖 **Generate agents** - Create agents for your use cases
3. 🔧 **Customize** - Edit agent code to fit your needs
4. 🚀 **Deploy** - Put your API in production
5. 📊 **Monitor** - Track usage and performance

## Resources

- [Full Documentation](README.md)
- [Quick Start Guide](QUICKSTART.md)
- [API Reference](http://localhost:8000/docs) (when running)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Notion API Docs](https://developers.notion.com)

## Support

Need help? Check:
1. This guide
2. `test_setup.py` output
3. Server logs in `logs/`
4. API documentation at `/docs`

---

**Ready to build?** Start with `python test_setup.py` and follow the prompts! 🎉
