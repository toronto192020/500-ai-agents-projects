#!/usr/bin/env python3
"""
Test setup script - Verify your environment is configured correctly
"""

import os
import sys
from pathlib import Path

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
        return False

def check_env_file():
    """Check if .env file exists"""
    if Path(".env").exists():
        print("✅ .env file found")
        return True
    else:
        print("❌ .env file not found - Copy .env.example to .env")
        return False

def check_api_keys():
    """Check if API keys are configured"""
    from dotenv import load_dotenv
    load_dotenv()
    
    keys_status = {}
    
    # Check OpenAI
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key != "sk-your-openai-api-key-here":
        print("✅ OPENAI_API_KEY configured")
        keys_status["openai"] = True
    else:
        print("⚠️  OPENAI_API_KEY not configured")
        keys_status["openai"] = False
    
    # Check API Key
    api_key = os.getenv("API_KEY")
    if api_key and api_key != "your-secure-api-key-here":
        print("✅ API_KEY configured")
        keys_status["api"] = True
    else:
        print("⚠️  API_KEY not configured (using default)")
        keys_status["api"] = False
    
    # Check optional keys
    notion_key = os.getenv("NOTION_API_KEY")
    if notion_key and notion_key != "secret_your-notion-integration-token":
        print("✅ NOTION_API_KEY configured")
        keys_status["notion"] = True
    else:
        print("ℹ️  NOTION_API_KEY not configured (optional)")
        keys_status["notion"] = False
    
    return keys_status

def check_dependencies():
    """Check if required packages are installed"""
    required = [
        "fastapi",
        "uvicorn",
        "pydantic",
        "openai",
        "python-dotenv",
        "jinja2",
        "pyyaml"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} not installed")
            missing.append(package)
    
    return len(missing) == 0, missing

def check_directories():
    """Check if required directories exist"""
    dirs = ["agents", "integrations", "examples", "logs"]
    
    for dir_name in dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            print(f"✅ {dir_name}/ directory")
        else:
            print(f"⚠️  {dir_name}/ directory missing - creating...")
            dir_path.mkdir(parents=True, exist_ok=True)
    
    return True

def main():
    """Run all checks"""
    print("🔍 AI Agent API Builder - Environment Check")
    print("=" * 50)
    print()
    
    print("1. Python Version:")
    python_ok = check_python_version()
    print()
    
    print("2. Environment File:")
    env_ok = check_env_file()
    print()
    
    print("3. API Keys:")
    keys_status = check_api_keys()
    print()
    
    print("4. Dependencies:")
    deps_ok, missing = check_dependencies()
    print()
    
    print("5. Directories:")
    dirs_ok = check_directories()
    print()
    
    print("=" * 50)
    print("Summary:")
    print()
    
    if python_ok and env_ok and deps_ok and dirs_ok:
        if keys_status.get("openai") and keys_status.get("api"):
            print("✅ All checks passed! You're ready to go!")
            print()
            print("Next steps:")
            print("1. Generate an agent: python generate_agent.py --type chatbot --name my-bot")
            print("2. Start the server: python run_server.py")
            print("3. Visit http://localhost:8000/docs")
        else:
            print("⚠️  Setup incomplete - Configure API keys in .env")
            print()
            print("Required:")
            if not keys_status.get("openai"):
                print("- Set OPENAI_API_KEY in .env")
            if not keys_status.get("api"):
                print("- Set API_KEY in .env (for authentication)")
    else:
        print("❌ Setup incomplete")
        print()
        if not python_ok:
            print("- Upgrade Python to 3.8+")
        if not env_ok:
            print("- Copy .env.example to .env")
        if not deps_ok:
            print(f"- Install missing packages: pip install {' '.join(missing)}")
        print()
        print("Run: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
