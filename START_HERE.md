# 🚀 START HERE - AI Agent API Builder

## What Is This?

I've built you a **complete framework** to quickly turn your ideas, Notion databases, ChatGPT prompts, and other tools into production-ready REST APIs.

**No more manual coding** - just generate agents and deploy!

## 📦 What You Got

```
/vercel/sandbox/
├── api_builder/              ← YOUR NEW API FRAMEWORK
│   ├── GET_STARTED.md        ← Read this first!
│   ├── generate_agent.py     ← Generate new agents
│   ├── run_server.py         ← Run your API server
│   ├── integrations/         ← Notion, ChatGPT, etc.
│   └── agents/               ← Your generated agents
│
├── IMPLEMENTATION_SUMMARY.md ← What I built for you
└── START_HERE.md            ← You are here!
```

## ⚡ Quick Start (5 Minutes)

### 1. Go to the API Builder

```bash
cd /vercel/sandbox/api_builder
```

### 2. Install Dependencies

```bash
pip3 install -r requirements.txt
```

### 3. Set Up Environment

```bash
# Copy the template
cp .env.example .env

# Edit .env and add your OpenAI API key
# You need at minimum:
# OPENAI_API_KEY=sk-your-actual-key-here
# API_KEY=choose-a-secure-password
```

### 4. Generate Your First Agent

```bash
# Create a chatbot agent
python3 generate_agent.py --type chatbot --name my-assistant
```

This creates:
- `agents/my_assistant.py` - The agent code
- `agents/my_assistant_config.yaml` - Configuration

### 5. Start the API Server

```bash
python3 run_server.py
```

Your API is now running at:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs

### 6. Test It!

**Option A: Browser**
Go to http://localhost:8000/docs and try the `/api/chat` endpoint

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

## 🎯 What Can You Build?

### 1. Notion-Powered Chatbot
Turn your Notion databases into a conversational AI

```bash
# Add to .env:
# NOTION_API_KEY=secret_xxxxx
# NOTION_DATABASE_ID=xxxxx

python3 generate_agent.py --type notion --name knowledge-bot
```

### 2. Research Assistant
Web search and analysis agent

```bash
python3 generate_agent.py --type research --name researcher
```

### 3. Data Analyst
SQL queries and data analysis

```bash
python3 generate_agent.py --type data --name analyst
```

### 4. Workflow Automator
Multi-step task automation

```bash
python3 generate_agent.py --type workflow --name automator
```

### 5. Custom Agent
Build anything you want!

```bash
python3 generate_agent.py --type chatbot --name custom-bot
# Then edit agents/custom_bot.py to customize
```

## 📚 Documentation

1. **api_builder/GET_STARTED.md** - Comprehensive guide (START HERE!)
2. **api_builder/QUICKSTART.md** - 5-minute tutorial
3. **api_builder/README.md** - Full API documentation
4. **IMPLEMENTATION_SUMMARY.md** - What I built for you

## 🔧 Available Agent Types

| Type | Description | Use Case |
|------|-------------|----------|
| `chatbot` | Simple conversational AI | Customer support, Q&A |
| `research` | Web search & analysis | Research assistant |
| `notion` | Notion database integration | Knowledge base bot |
| `data` | SQL & data analysis | Data analyst |
| `workflow` | Multi-step automation | Task automation |

## 🎨 Customization

After generating an agent, you can customize it:

1. **Edit the code**: `agents/your_agent.py`
   - Change the system prompt
   - Add custom functions
   - Modify behavior

2. **Edit the config**: `agents/your_agent_config.yaml`
   - Enable/disable
   - Change description
   - Update tools

3. **Restart the server** to load changes

## 🔐 API Keys You Need

### Required
- **OPENAI_API_KEY** - Get from https://platform.openai.com
- **API_KEY** - Choose any secure password (for your API authentication)

### Optional
- **NOTION_API_KEY** - For Notion integration (https://www.notion.so/my-integrations)
- **ANTHROPIC_API_KEY** - For Claude models
- **TAVILY_API_KEY** - For web search
- **GENSPARK_API_KEY** - For Genspark integration

## 🚀 Deployment

### Local Development
```bash
python3 run_server.py
```

### Docker
```bash
cd api_builder
docker build -t my-ai-agents .
docker run -p 8000:8000 --env-file .env my-ai-agents
```

### Cloud (Vercel, AWS, GCP, Azure)
See `api_builder/README.md` for deployment guides

## 💡 Examples

### Example 1: Build a Support Bot

```bash
# 1. Generate the agent
python3 generate_agent.py --type chatbot --name support-bot

# 2. Customize the prompt in agents/support_bot.py
# 3. Start the server
python3 run_server.py

# 4. Use it!
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{"message": "How do I reset my password?", "agent_name": "support-bot"}'
```

### Example 2: Notion Knowledge Base

```bash
# 1. Get Notion API key and database ID
# 2. Add to .env
# 3. Generate agent
python3 generate_agent.py --type notion --name kb-bot

# 4. Start server
python3 run_server.py

# 5. Ask questions about your Notion database!
```

### Example 3: Multi-Agent System

```bash
# Create multiple specialized agents
python3 generate_agent.py --type research --name researcher
python3 generate_agent.py --type chatbot --name writer
python3 generate_agent.py --type data --name analyst

# All run on the same server
# Choose which one to use via agent_name parameter
```

## 🆘 Troubleshooting

### "OPENAI_API_KEY not found"
1. Create `.env` file: `cp .env.example .env`
2. Add your actual API key
3. Restart the server

### "No agents available"
1. Generate at least one agent
2. Check `agents/` directory has files
3. Ensure agent is enabled in config

### "Invalid API key" (401)
1. Set `API_KEY` in `.env`
2. Use same key in `X-API-Key` header

### Import errors
```bash
pip3 install -r requirements.txt
```

## 📞 Need Help?

1. Read `api_builder/GET_STARTED.md` - Most comprehensive guide
2. Check `api_builder/QUICKSTART.md` - Quick tutorial
3. Run `python3 test_setup.py` - Verify your setup
4. Visit http://localhost:8000/docs - Interactive API docs

## 🎉 You're Ready!

**Next steps:**
1. `cd /vercel/sandbox/api_builder`
2. `pip3 install -r requirements.txt`
3. `cp .env.example .env` (and add your API keys)
4. `python3 generate_agent.py --type chatbot --name my-bot`
5. `python3 run_server.py`
6. Visit http://localhost:8000/docs

**That's it!** You now have a production-ready AI agent API! 🚀

---

**Questions?** Read the detailed guides in `api_builder/GET_STARTED.md`
