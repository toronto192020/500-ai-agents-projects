#!/usr/bin/env python3
"""
AI Agent Generator
Quickly generate new AI agent APIs from templates
"""

import argparse
import os
from pathlib import Path
from jinja2 import Template
import yaml

AGENT_TEMPLATES = {
    "chatbot": {
        "description": "Simple conversational chatbot",
        "tools": ["chat"],
        "model": "gpt-4"
    },
    "research": {
        "description": "Research agent with web search",
        "tools": ["web_search", "scraper", "summarizer"],
        "model": "gpt-4"
    },
    "notion": {
        "description": "Notion database integration agent",
        "tools": ["notion_query", "notion_update"],
        "model": "gpt-4"
    },
    "data": {
        "description": "Data analysis and query agent",
        "tools": ["sql_query", "data_analysis"],
        "model": "gpt-4"
    },
    "workflow": {
        "description": "Multi-step workflow automation",
        "tools": ["custom"],
        "model": "gpt-4"
    }
}

AGENT_TEMPLATE = """\"\"\"
{{ name }} - {{ description }}
Auto-generated AI Agent
\"\"\"

from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
from openai import OpenAI
import os

class {{ class_name }}Request(BaseModel):
    message: str = Field(..., description="User message")
    context: Optional[Dict[str, Any]] = Field(default=None, description="Additional context")
    session_id: Optional[str] = Field(default=None, description="Session ID for conversation history")

class {{ class_name }}Response(BaseModel):
    response: str = Field(..., description="Agent response")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Response metadata")

class {{ class_name }}:
    \"\"\"{{ description }}\"\"\"
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "{{ model }}"
        self.name = "{{ name }}"
        self.description = "{{ description }}"
        self.tools = {{ tools }}
        self.conversation_history = {}
    
    def _get_system_prompt(self) -> str:
        \"\"\"Get the system prompt for this agent\"\"\"
        return \"\"\"You are {{ name }}, {{ description }}.
        
Your capabilities include:
{% for tool in tools %}
- {{ tool }}
{% endfor %}

Provide helpful, accurate, and concise responses.
\"\"\"
    
    def _get_conversation_history(self, session_id: str) -> List[Dict[str, str]]:
        \"\"\"Get conversation history for a session\"\"\"
        if session_id not in self.conversation_history:
            self.conversation_history[session_id] = []
        return self.conversation_history[session_id]
    
    def _add_to_history(self, session_id: str, role: str, content: str):
        \"\"\"Add message to conversation history\"\"\"
        if session_id not in self.conversation_history:
            self.conversation_history[session_id] = []
        self.conversation_history[session_id].append({
            "role": role,
            "content": content
        })
        # Keep only last 10 messages
        if len(self.conversation_history[session_id]) > 10:
            self.conversation_history[session_id] = self.conversation_history[session_id][-10:]
    
    async def process(self, request: {{ class_name }}Request) -> {{ class_name }}Response:
        \"\"\"Process a request and return a response\"\"\"
        try:
            session_id = request.session_id or "default"
            
            # Build messages
            messages = [{"role": "system", "content": self._get_system_prompt()}]
            
            # Add conversation history
            messages.extend(self._get_conversation_history(session_id))
            
            # Add current message
            messages.append({"role": "user", "content": request.message})
            
            # Call OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            assistant_message = response.choices[0].message.content
            
            # Update history
            self._add_to_history(session_id, "user", request.message)
            self._add_to_history(session_id, "assistant", assistant_message)
            
            return {{ class_name }}Response(
                response=assistant_message,
                metadata={
                    "model": self.model,
                    "tokens_used": response.usage.total_tokens,
                    "session_id": session_id
                }
            )
        
        except Exception as e:
            return {{ class_name }}Response(
                response=f"Error processing request: {str(e)}",
                metadata={"error": True}
            )
    
    def get_info(self) -> Dict[str, Any]:
        \"\"\"Get agent information\"\"\"
        return {
            "name": self.name,
            "description": self.description,
            "model": self.model,
            "tools": self.tools
        }

# Create agent instance
agent = {{ class_name }}()
"""

def to_class_name(name: str) -> str:
    """Convert agent name to class name"""
    return ''.join(word.capitalize() for word in name.replace('-', '_').split('_')) + 'Agent'

def generate_agent(agent_type: str, name: str, output_dir: str = "agents"):
    """Generate a new agent from template"""
    
    if agent_type not in AGENT_TEMPLATES:
        print(f"Error: Unknown agent type '{agent_type}'")
        print(f"Available types: {', '.join(AGENT_TEMPLATES.keys())}")
        return
    
    template_config = AGENT_TEMPLATES[agent_type]
    class_name = to_class_name(name)
    
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate agent file
    template = Template(AGENT_TEMPLATE)
    agent_code = template.render(
        name=name,
        class_name=class_name,
        description=template_config["description"],
        tools=template_config["tools"],
        model=template_config["model"]
    )
    
    # Write agent file
    agent_file = output_path / f"{name.replace('-', '_')}.py"
    agent_file.write_text(agent_code)
    
    # Generate config file
    config = {
        "name": name,
        "type": agent_type,
        "class_name": class_name,
        "description": template_config["description"],
        "model": template_config["model"],
        "tools": template_config["tools"],
        "enabled": True
    }
    
    config_file = output_path / f"{name.replace('-', '_')}_config.yaml"
    with open(config_file, 'w') as f:
        yaml.dump(config, f, default_flow_style=False)
    
    print(f"✅ Generated agent: {name}")
    print(f"   Type: {agent_type}")
    print(f"   File: {agent_file}")
    print(f"   Config: {config_file}")
    print(f"\nNext steps:")
    print(f"1. Review and customize {agent_file}")
    print(f"2. Add the agent to your API server")
    print(f"3. Test with: python test_agent.py {name}")

def main():
    parser = argparse.ArgumentParser(description="Generate AI Agent APIs")
    parser.add_argument("--type", "-t", required=True, 
                       choices=list(AGENT_TEMPLATES.keys()),
                       help="Type of agent to generate")
    parser.add_argument("--name", "-n", required=True,
                       help="Name of the agent (e.g., my-assistant)")
    parser.add_argument("--output", "-o", default="agents",
                       help="Output directory (default: agents)")
    parser.add_argument("--list", "-l", action="store_true",
                       help="List available agent types")
    
    args = parser.parse_args()
    
    if args.list:
        print("Available agent types:")
        for agent_type, config in AGENT_TEMPLATES.items():
            print(f"\n  {agent_type}:")
            print(f"    Description: {config['description']}")
            print(f"    Tools: {', '.join(config['tools'])}")
            print(f"    Model: {config['model']}")
        return
    
    generate_agent(args.type, args.name, args.output)

if __name__ == "__main__":
    main()
