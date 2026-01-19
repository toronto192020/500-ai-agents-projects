# 🤖 AI Agent API Builder - Ready to Use!

## 🎯 What This Is

A **complete framework** to turn your Notion databases, ChatGPT prompts, and tools into production-ready REST APIs - **in seconds, not hours**.

## 🚀 Get Started in 3 Steps

### 1. Navigate to the Framework
```bash
cd /vercel/sandbox/api_builder
```

### 2. Read the Guide
```bash
cat GET_STARTED.md
# Or open it in your editor
```

### 3. Follow the Quick Start
```bash
# Install dependencies
pip3 install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Generate an agent
python3 generate_agent.py --type chatbot --name my-bot

# Start the server
python3 run_server.py

# Visit http://localhost:8000/docs
```

## 📚 Documentation

| File | Purpose |
|------|---------|
| **START_HERE.md** | Quick overview and links |
| **FINAL_SUMMARY.md** | Complete summary of what was built |
| **api_builder/GET_STARTED.md** | **👈 START HERE** - Comprehensive guide |
| **api_builder/QUICKSTART.md** | 5-minute tutorial |
| **api_builder/EXAMPLES.md** | Real-world examples |
| **api_builder/README.md** | Full API documentation |

## 🎯 What You Can Build

- ✅ **Chatbots** - Customer support, Q&A, assistants
- ✅ **Research Agents** - Web search and analysis
- ✅ **Notion Bots** - Query and update Notion databases
- ✅ **Data Analysts** - SQL queries and insights
- ✅ **Workflow Automators** - Multi-step task execution

## 🔑 What You Need

1. **Python 3.8+** (you have 3.9.25 ✅)
2. **OpenAI API Key** - Get from https://platform.openai.com
3. **5 minutes** to set up

## 📦 What's Included

```
api_builder/
├── generate_agent.py       # Generate new agents
├── run_server.py           # Run the API server
├── test_setup.py           # Verify your setup
├── integrations/           # Notion, ChatGPT, etc.
├── agents/                 # Your generated agents
└── [Full documentation]
```

## 🎨 Example Usage

```bash
# Generate a chatbot
python3 generate_agent.py --type chatbot --name support-bot

# Generate a Notion bot
python3 generate_agent.py --type notion --name kb-bot

# Generate a research agent
python3 generate_agent.py --type research --name researcher

# Start the server
python3 run_server.py

# Test your API
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{"message": "Hello!", "agent_name": "support-bot"}'
```

## 🐳 Deployment

### Local
```bash
python3 run_server.py
```

### Docker
```bash
docker build -t my-ai-agents api_builder/
docker run -p 8000:8000 --env-file api_builder/.env my-ai-agents
```

### Cloud
- Vercel, AWS, GCP, Azure - See documentation

## 💡 Quick Examples

### Customer Support Bot
```bash
python3 generate_agent.py --type chatbot --name support
# Edit agents/support.py to customize
python3 run_server.py
```

### Notion Knowledge Base
```bash
# Add NOTION_API_KEY to .env
python3 generate_agent.py --type notion --name kb
python3 run_server.py
```

### Research Assistant
```bash
python3 generate_agent.py --type research --name researcher
python3 run_server.py
```

## 🎉 You're Ready!

**Next step:** Read `api_builder/GET_STARTED.md` for the complete guide.

**Quick start:**
```bash
cd api_builder
python3 test_setup.py
```

---

**Questions?** Check the documentation in `api_builder/` or visit http://localhost:8000/docs when the server is running.

**Happy building!** 🚀
