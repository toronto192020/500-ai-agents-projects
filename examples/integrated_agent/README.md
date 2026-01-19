# Integrated AI Agent with Genspark, OpenAI, and Notion

This example demonstrates how to build a simple AI agent that integrates multiple APIs to create a comprehensive research and knowledge management workflow.

## Features

- **AI-Powered Search**: Uses Genspark API to perform intelligent searches and generate custom content pages
- **Content Processing**: Leverages OpenAI's ChatGPT to analyze and summarize search results
- **Knowledge Storage**: Automatically stores processed information in Notion for easy access and organization

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Get API Keys**:
   - **Genspark**: Sign up at [genspark.ai](https://www.genspark.ai/) and get your API key
   - **OpenAI**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - **Notion**: Create an integration at [Notion Integrations](https://www.notion.so/my-integrations)

3. **Setup Notion Database**:
   - Create a new database in Notion
   - Add your integration to the database
   - Copy the database ID from the URL (the long string after the last slash)

4. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your actual API keys
   ```

## Usage

```python
from integrated_ai_agent import IntegratedAIAgent

agent = IntegratedAIAgent()
result = agent.run_integrated_workflow("What are the latest AI developments?")

print(result['processed_content'])  # ChatGPT summary
print(result['notion_result'])      # Notion page URL
```

Or run the example:
```bash
python integrated_ai_agent.py
```

## API Requirements

This agent requires API keys for:
- **Genspark API**: For AI-powered search and content generation
- **OpenAI API**: For ChatGPT content processing
- **Notion API**: For storing results in collaborative workspaces

## Workflow

1. **Search**: Genspark API generates custom content based on your query
2. **Process**: ChatGPT analyzes and summarizes the search results
3. **Store**: Results are automatically saved to your Notion database

## Customization

You can modify the agent behavior by:
- Changing the ChatGPT model (currently using gpt-3.5-turbo)
- Adjusting the Notion database structure
- Modifying the search parameters in the Genspark API call

## Error Handling

The agent includes comprehensive error handling for:
- Missing API keys
- Network timeouts
- API rate limits
- Invalid responses

Make sure all environment variables are properly set before running.