#!/usr/bin/env python3
"""
AI Agent API Server
FastAPI server for hosting AI agents
"""

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import os
import importlib
import yaml
from pathlib import Path
from dotenv import load_dotenv
import uvicorn

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI Agent API",
    description="REST API for AI Agents",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global agent registry
agents = {}

# Security
API_KEY = os.getenv("API_KEY", "dev-key-change-in-production")

async def verify_api_key(x_api_key: str = Header(None)):
    """Verify API key"""
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key

# Models
class ChatRequest(BaseModel):
    message: str
    agent_name: Optional[str] = None
    context: Optional[Dict[str, Any]] = None
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    agent: str
    metadata: Optional[Dict[str, Any]] = None

class AgentInfo(BaseModel):
    name: str
    description: str
    model: str
    tools: List[str]
    enabled: bool

# Load agents from agents directory
def load_agents():
    """Load all agents from the agents directory"""
    agents_dir = Path("agents")
    if not agents_dir.exists():
        print("⚠️  No agents directory found. Creating...")
        agents_dir.mkdir(parents=True)
        return
    
    config_files = list(agents_dir.glob("*_config.yaml"))
    
    if not config_files:
        print("⚠️  No agent configurations found in agents/")
        return
    
    for config_file in config_files:
        try:
            with open(config_file) as f:
                config = yaml.safe_load(f)
            
            if not config.get("enabled", True):
                continue
            
            # Import agent module
            module_name = config_file.stem.replace("_config", "")
            module_path = f"agents.{module_name}"
            
            try:
                module = importlib.import_module(module_path)
                agent_instance = module.agent
                agents[config["name"]] = {
                    "instance": agent_instance,
                    "config": config
                }
                print(f"✅ Loaded agent: {config['name']}")
            except Exception as e:
                print(f"❌ Failed to load agent {config['name']}: {e}")
        
        except Exception as e:
            print(f"❌ Failed to load config {config_file}: {e}")

# Routes
@app.on_event("startup")
async def startup_event():
    """Load agents on startup"""
    print("🚀 Starting AI Agent API Server...")
    load_agents()
    print(f"📊 Loaded {len(agents)} agent(s)")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Agent API Server",
        "version": "1.0.0",
        "docs": "/docs",
        "agents": len(agents)
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "agents_loaded": len(agents)
    }

@app.get("/api/agents", response_model=List[AgentInfo])
async def list_agents(api_key: str = Depends(verify_api_key)):
    """List all available agents"""
    return [
        AgentInfo(
            name=name,
            description=data["config"]["description"],
            model=data["config"]["model"],
            tools=data["config"]["tools"],
            enabled=data["config"].get("enabled", True)
        )
        for name, data in agents.items()
    ]

@app.get("/api/agents/{agent_name}")
async def get_agent_info(agent_name: str, api_key: str = Depends(verify_api_key)):
    """Get information about a specific agent"""
    if agent_name not in agents:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")
    
    agent_data = agents[agent_name]
    return {
        "name": agent_name,
        "config": agent_data["config"],
        "info": agent_data["instance"].get_info()
    }

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, api_key: str = Depends(verify_api_key)):
    """Send a message to an agent"""
    # Determine which agent to use
    agent_name = request.agent_name or list(agents.keys())[0] if agents else None
    
    if not agent_name:
        raise HTTPException(status_code=400, detail="No agents available")
    
    if agent_name not in agents:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")
    
    # Get agent instance
    agent = agents[agent_name]["instance"]
    
    # Create request object for agent
    from pydantic import BaseModel
    
    class AgentRequest(BaseModel):
        message: str
        context: Optional[Dict[str, Any]] = None
        session_id: Optional[str] = None
    
    agent_request = AgentRequest(
        message=request.message,
        context=request.context,
        session_id=request.session_id
    )
    
    # Process request
    try:
        response = await agent.process(agent_request)
        return ChatResponse(
            response=response.response,
            agent=agent_name,
            metadata=response.metadata
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.post("/api/agents/{agent_name}/invoke")
async def invoke_agent(
    agent_name: str,
    request: Dict[str, Any],
    api_key: str = Depends(verify_api_key)
):
    """Invoke a specific agent with custom parameters"""
    if agent_name not in agents:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")
    
    agent = agents[agent_name]["instance"]
    
    try:
        # Create request object
        from pydantic import BaseModel
        
        class AgentRequest(BaseModel):
            message: str
            context: Optional[Dict[str, Any]] = None
            session_id: Optional[str] = None
        
        agent_request = AgentRequest(**request)
        response = await agent.process(agent_request)
        
        return {
            "agent": agent_name,
            "response": response.response,
            "metadata": response.metadata
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error invoking agent: {str(e)}")

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc)
        }
    )

def main():
    """Run the server"""
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    print(f"\n🌐 Starting server on http://{host}:{port}")
    print(f"📚 API Documentation: http://{host}:{port}/docs")
    print(f"🔑 API Key: {API_KEY}\n")
    
    uvicorn.run(
        "run_server:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()
