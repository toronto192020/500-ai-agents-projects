# 📚 Examples - AI Agent API Builder

Real-world examples of what you can build with this framework.

## Example 1: Customer Support Bot

### Generate the Agent
```bash
python3 generate_agent.py --type chatbot --name support-bot
```

### Customize the System Prompt
Edit `agents/support_bot.py`:

```python
def _get_system_prompt(self) -> str:
    return """You are a helpful customer support assistant for TechCorp.

Your responsibilities:
- Answer common questions about our products
- Help troubleshoot technical issues
- Provide account information
- Escalate complex issues to human agents

Be friendly, professional, and concise. If you don't know something, admit it and offer to connect them with a human agent.

Common FAQs:
- Password reset: Guide users to /reset-password
- Billing questions: Check account status and explain charges
- Technical issues: Gather details and provide troubleshooting steps
"""
```

### Use It
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "message": "How do I reset my password?",
    "agent_name": "support-bot",
    "session_id": "user-123"
  }'
```

---

## Example 2: Notion Knowledge Base Bot

### Setup Notion
1. Create a Notion integration at https://www.notion.so/my-integrations
2. Share your database with the integration
3. Get the database ID from the URL

### Configure Environment
Add to `.env`:
```env
NOTION_API_KEY=secret_xxxxxxxxxxxxx
NOTION_DATABASE_ID=xxxxxxxxxxxxx
```

### Generate the Agent
```bash
python3 generate_agent.py --type notion --name kb-bot
```

### Customize to Use Notion
Edit `agents/kb_bot.py`:

```python
from integrations.notion_integration import NotionIntegration
import os

class KbBotAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.notion = NotionIntegration()
        self.database_id = os.getenv("NOTION_DATABASE_ID")
        # ... rest of init
    
    def _search_knowledge_base(self, query: str) -> str:
        """Search Notion database for relevant information"""
        results = self.notion.query_database(self.database_id)
        formatted = self.notion.format_database_results(results)
        
        # Simple search - you can make this more sophisticated
        relevant = [
            r for r in formatted 
            if query.lower() in str(r.get('properties', {})).lower()
        ]
        
        return str(relevant[:5])  # Return top 5 results
    
    async def process(self, request):
        # Search knowledge base first
        kb_results = self._search_knowledge_base(request.message)
        
        # Add to context
        messages = [
            {"role": "system", "content": self._get_system_prompt()},
            {"role": "system", "content": f"Knowledge base results: {kb_results}"}
        ]
        messages.extend(self._get_conversation_history(request.session_id or "default"))
        messages.append({"role": "user", "content": request.message})
        
        # ... rest of processing
```

### Use It
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "message": "What is our refund policy?",
    "agent_name": "kb-bot"
  }'
```

---

## Example 3: Research Assistant

### Generate the Agent
```bash
python3 generate_agent.py --type research --name researcher
```

### Add Web Search Capability
Edit `agents/researcher.py`:

```python
import requests
from bs4 import BeautifulSoup

class ResearcherAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.search_api_key = os.getenv("TAVILY_API_KEY")  # or other search API
        # ... rest of init
    
    def _web_search(self, query: str) -> list:
        """Perform web search"""
        # Using Tavily API as example
        if not self.search_api_key:
            return []
        
        response = requests.post(
            "https://api.tavily.com/search",
            json={"query": query, "api_key": self.search_api_key}
        )
        return response.json().get("results", [])
    
    def _scrape_url(self, url: str) -> str:
        """Scrape content from URL"""
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            # Extract main content
            return soup.get_text()[:5000]  # First 5000 chars
        except:
            return ""
    
    async def process(self, request):
        # Perform web search
        search_results = self._web_search(request.message)
        
        # Scrape top results
        content = []
        for result in search_results[:3]:
            scraped = self._scrape_url(result.get('url', ''))
            if scraped:
                content.append(scraped)
        
        # Build context
        context = f"Web search results:\n{'\n\n'.join(content)}"
        
        messages = [
            {"role": "system", "content": self._get_system_prompt()},
            {"role": "system", "content": context},
            {"role": "user", "content": request.message}
        ]
        
        # ... rest of processing
```

### Use It
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "message": "What are the latest developments in AI agents?",
    "agent_name": "researcher"
  }'
```

---

## Example 4: Multi-Agent Workflow

### Create Multiple Agents
```bash
python3 generate_agent.py --type research --name researcher
python3 generate_agent.py --type chatbot --name writer
python3 generate_agent.py --type chatbot --name editor
```

### Orchestrate Them
Create `agents/workflow_orchestrator.py`:

```python
import requests

class WorkflowOrchestrator:
    def __init__(self, api_url="http://localhost:8000", api_key="your-api-key"):
        self.api_url = api_url
        self.api_key = api_key
    
    def invoke_agent(self, agent_name: str, message: str, session_id: str = None):
        """Invoke a specific agent"""
        response = requests.post(
            f"{self.api_url}/api/chat",
            headers={
                "Content-Type": "application/json",
                "X-API-Key": self.api_key
            },
            json={
                "message": message,
                "agent_name": agent_name,
                "session_id": session_id
            }
        )
        return response.json()
    
    def research_write_edit_workflow(self, topic: str):
        """Multi-step workflow: research → write → edit"""
        
        # Step 1: Research
        print("Step 1: Researching...")
        research = self.invoke_agent(
            "researcher",
            f"Research the topic: {topic}"
        )
        research_content = research.get("response")
        
        # Step 2: Write
        print("Step 2: Writing...")
        article = self.invoke_agent(
            "writer",
            f"Write an article based on this research:\n{research_content}"
        )
        article_content = article.get("response")
        
        # Step 3: Edit
        print("Step 3: Editing...")
        final = self.invoke_agent(
            "editor",
            f"Edit and improve this article:\n{article_content}"
        )
        
        return final.get("response")

# Use it
orchestrator = WorkflowOrchestrator()
result = orchestrator.research_write_edit_workflow("AI Agent Frameworks")
print(result)
```

---

## Example 5: Slack Bot Integration

### Create a Slack Bot
```python
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import requests
import os

app = App(token=os.getenv("SLACK_BOT_TOKEN"))

def chat_with_agent(message: str, agent_name: str = "support-bot"):
    """Send message to your AI agent API"""
    response = requests.post(
        "http://localhost:8000/api/chat",
        headers={
            "Content-Type": "application/json",
            "X-API-Key": os.getenv("API_KEY")
        },
        json={
            "message": message,
            "agent_name": agent_name
        }
    )
    return response.json().get("response")

@app.message(".*")
def handle_message(message, say):
    """Handle all messages"""
    user_message = message['text']
    
    # Get response from AI agent
    response = chat_with_agent(user_message)
    
    # Reply in Slack
    say(response)

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN"))
    handler.start()
```

---

## Example 6: Discord Bot Integration

### Create a Discord Bot
```python
import discord
import requests
import os

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def chat_with_agent(message: str, agent_name: str = "support-bot"):
    """Send message to your AI agent API"""
    response = requests.post(
        "http://localhost:8000/api/chat",
        headers={
            "Content-Type": "application/json",
            "X-API-Key": os.getenv("API_KEY")
        },
        json={
            "message": message,
            "agent_name": agent_name
        }
    )
    return response.json().get("response")

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.event
async def on_message(message):
    # Don't respond to ourselves
    if message.author == client.user:
        return
    
    # Only respond to mentions
    if client.user.mentioned_in(message):
        user_message = message.content.replace(f'<@{client.user.id}>', '').strip()
        
        # Get response from AI agent
        response = chat_with_agent(user_message)
        
        # Reply in Discord
        await message.channel.send(response)

client.run(os.getenv("DISCORD_BOT_TOKEN"))
```

---

## Example 7: Web Interface

### Create a Simple Web UI
```html
<!DOCTYPE html>
<html>
<head>
    <title>AI Agent Chat</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; }
        #chat { border: 1px solid #ccc; height: 400px; overflow-y: scroll; padding: 10px; }
        .message { margin: 10px 0; }
        .user { color: blue; }
        .agent { color: green; }
        #input { width: 80%; padding: 10px; }
        #send { padding: 10px 20px; }
    </style>
</head>
<body>
    <h1>AI Agent Chat</h1>
    <div id="chat"></div>
    <input type="text" id="input" placeholder="Type your message...">
    <button id="send">Send</button>

    <script>
        const API_URL = 'http://localhost:8000/api/chat';
        const API_KEY = 'your-api-key';
        const AGENT_NAME = 'support-bot';

        async function sendMessage(message) {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-API-Key': API_KEY
                },
                body: JSON.stringify({
                    message: message,
                    agent_name: AGENT_NAME
                })
            });
            return await response.json();
        }

        function addMessage(text, isUser) {
            const chat = document.getElementById('chat');
            const div = document.createElement('div');
            div.className = `message ${isUser ? 'user' : 'agent'}`;
            div.textContent = `${isUser ? 'You' : 'Agent'}: ${text}`;
            chat.appendChild(div);
            chat.scrollTop = chat.scrollHeight;
        }

        document.getElementById('send').addEventListener('click', async () => {
            const input = document.getElementById('input');
            const message = input.value.trim();
            if (!message) return;

            addMessage(message, true);
            input.value = '';

            const response = await sendMessage(message);
            addMessage(response.response, false);
        });

        document.getElementById('input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                document.getElementById('send').click();
            }
        });
    </script>
</body>
</html>
```

---

## More Examples

Check the `examples/` directory for more:
- Email automation
- Calendar integration
- Database queries
- File processing
- And more!

## Need Help?

- Read `GET_STARTED.md` for comprehensive guide
- Check `QUICKSTART.md` for quick tutorial
- Visit http://localhost:8000/docs for API reference
