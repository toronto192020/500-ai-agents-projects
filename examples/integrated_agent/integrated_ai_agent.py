#!/usr/bin/env python3
"""
Integrated AI Agent using CrewAI with Genspark, OpenAI, and Notion APIs

This agent demonstrates how to build a simple AI agent that:
1. Uses Genspark API for AI-powered search and content generation
2. Leverages OpenAI API for ChatGPT response processing
3. Stores results in Notion using the Notion API

Requirements:
- CrewAI: pip install crewai
- OpenAI: pip install openai
- Notion SDK: pip install notion-client
- Requests: pip install requests

Environment Variables Required:
- GENSPARK_API_KEY: Your Genspark API key
- OPENAI_API_KEY: Your OpenAI API key
- NOTION_TOKEN: Your Notion integration token
- NOTION_DATABASE_ID: The ID of your Notion database to store results
"""

import os
import requests
from crewai import Agent, Task, Crew
from openai import OpenAI
from notion_client import Client as NotionClient
from datetime import datetime


class IntegratedAIAgent:
    def __init__(self):
        # Initialize API clients
        self.genspark_api_key = os.getenv('GENSPARK_API_KEY')
        self.openai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.notion_client = NotionClient(auth=os.getenv('NOTION_TOKEN'))
        self.notion_database_id = os.getenv('NOTION_DATABASE_ID')

        if not all([self.genspark_api_key, self.openai_client.api_key, self.notion_client.auth, self.notion_database_id]):
            raise ValueError("Missing required environment variables. Please set GENSPARK_API_KEY, OPENAI_API_KEY, NOTION_TOKEN, and NOTION_DATABASE_ID")

        # Initialize CrewAI agents
        self.search_agent = Agent(
            role='AI-Powered Search Specialist',
            goal='Use Genspark API to perform intelligent searches and generate comprehensive content',
            backstory='You are an expert at using AI-powered search engines to find and synthesize information from multiple sources.',
            verbose=True
        )

        self.processing_agent = Agent(
            role='Content Processor',
            goal='Process and enhance content using ChatGPT for better understanding and insights',
            backstory='You specialize in taking raw information and transforming it into clear, actionable insights using advanced language models.',
            verbose=True
        )

        self.storage_agent = Agent(
            role='Knowledge Organizer',
            goal='Store processed information in Notion for easy access and organization',
            backstory='You are skilled at organizing information in collaborative workspaces and maintaining knowledge bases.',
            verbose=True
        )

    def search_with_genspark(self, query: str) -> str:
        """
        Perform AI-powered search using Genspark API
        """
        try:
            url = 'https://api.genspark.ai/v1/query'
            headers = {
                'Authorization': f'Bearer {self.genspark_api_key}',
                'Content-Type': 'application/json'
            }
            payload = {
                'query': query,
                'generate_page': True  # Request a custom Sparkpage
            }

            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()

            result = response.json()
            return result.get('sparkpage_content', 'No content generated')

        except requests.exceptions.RequestException as e:
            return f"Error with Genspark API: {str(e)}"

    def process_with_chatgpt(self, content: str, query: str) -> str:
        """
        Process content using OpenAI ChatGPT
        """
        try:
            prompt = f"""
            Based on the following search results for the query "{query}",
            please provide a concise summary and key insights:

            {content}

            Please structure your response with:
            1. A brief summary (2-3 sentences)
            2. Key insights or findings
            3. Any recommendations or next steps
            """

            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that analyzes search results and provides clear insights."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"Error with OpenAI API: {str(e)}"

    def store_in_notion(self, title: str, summary: str, insights: str) -> str:
        """
        Store processed information in Notion
        """
        try:
            # Create a new page in the Notion database
            new_page = {
                "parent": {"database_id": self.notion_database_id},
                "properties": {
                    "Name": {
                        "title": [
                            {
                                "text": {
                                    "content": title
                                }
                            }
                        ]
                    },
                    "Date": {
                        "date": {
                            "start": datetime.now().isoformat()
                        }
                    },
                    "Status": {
                        "select": {
                            "name": "Completed"
                        }
                    }
                },
                "children": [
                    {
                        "object": "block",
                        "type": "heading_2",
                        "heading_2": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": "Summary"
                                    }
                                }
                            ]
                        }
                    },
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": summary
                                    }
                                }
                            ]
                        }
                    },
                    {
                        "object": "block",
                        "type": "heading_2",
                        "heading_2": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": "Key Insights"
                                    }
                                }
                            ]
                        }
                    },
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": insights
                                    }
                                }
                            ]
                        }
                    }
                ]
            }

            response = self.notion_client.pages.create(**new_page)
            return f"Successfully stored in Notion: {response['url']}"

        except Exception as e:
            return f"Error storing in Notion: {str(e)}"

    def run_integrated_workflow(self, query: str) -> dict:
        """
        Run the complete integrated workflow
        """
        print(f"🔍 Searching with Genspark for: {query}")
        search_results = self.search_with_genspark(query)

        print("🤖 Processing with ChatGPT...")
        processed_content = self.process_with_chatgpt(search_results, query)

        print("📝 Storing in Notion...")
        notion_result = self.store_in_notion(
            title=f"AI Research: {query}",
            summary=processed_content.split('\n\n')[0] if '\n\n' in processed_content else processed_content[:200] + "...",
            insights=processed_content
        )

        return {
            "query": query,
            "search_results": search_results,
            "processed_content": processed_content,
            "notion_result": notion_result
        }


def main():
    """
    Main function to demonstrate the integrated AI agent
    """
    # Example usage
    agent = IntegratedAIAgent()

    # Example query - you can modify this
    query = "What are the latest developments in AI agent frameworks?"

    try:
        result = agent.run_integrated_workflow(query)

        print("\n" + "="*50)
        print("INTEGRATED AI AGENT RESULTS")
        print("="*50)
        print(f"Query: {result['query']}")
        print(f"Search Results Length: {len(result['search_results'])} characters")
        print(f"Processed Content Length: {len(result['processed_content'])} characters")
        print(f"Notion Storage: {result['notion_result']}")
        print("="*50)

    except Exception as e:
        print(f"Error running integrated workflow: {str(e)}")


if __name__ == "__main__":
    main()