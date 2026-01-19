"""
ChatGPT/OpenAI Integration for AI Agents
Provides advanced ChatGPT capabilities with function calling, streaming, etc.
"""

from typing import Dict, Any, List, Optional, Callable
from openai import OpenAI
import os
import json

class ChatGPTIntegration:
    """Advanced ChatGPT integration with function calling and streaming"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4-turbo-preview"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY not found in environment")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        self.functions = {}
    
    def register_function(
        self,
        name: str,
        description: str,
        parameters: Dict[str, Any],
        function: Callable
    ):
        """Register a function that can be called by ChatGPT"""
        self.functions[name] = {
            "definition": {
                "name": name,
                "description": description,
                "parameters": parameters
            },
            "callable": function
        }
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        use_functions: bool = True
    ) -> Dict[str, Any]:
        """Send a chat request to ChatGPT"""
        try:
            params = {
                "model": self.model,
                "messages": messages,
                "temperature": temperature
            }
            
            if max_tokens:
                params["max_tokens"] = max_tokens
            
            if use_functions and self.functions:
                params["tools"] = [
                    {"type": "function", "function": func["definition"]}
                    for func in self.functions.values()
                ]
                params["tool_choice"] = "auto"
            
            response = self.client.chat.completions.create(**params)
            
            # Handle function calls
            message = response.choices[0].message
            
            if message.tool_calls:
                # Execute function calls
                function_results = []
                for tool_call in message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    if function_name in self.functions:
                        result = self.functions[function_name]["callable"](**function_args)
                        function_results.append({
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": json.dumps(result)
                        })
                
                # Get final response with function results
                messages.append(message)
                messages.extend(function_results)
                
                final_response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages
                )
                
                return {
                    "content": final_response.choices[0].message.content,
                    "function_calls": [
                        {
                            "name": tc.function.name,
                            "arguments": json.loads(tc.function.arguments)
                        }
                        for tc in message.tool_calls
                    ],
                    "tokens_used": final_response.usage.total_tokens
                }
            
            return {
                "content": message.content,
                "tokens_used": response.usage.total_tokens
            }
        
        except Exception as e:
            raise Exception(f"Error in ChatGPT request: {str(e)}")
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for texts"""
        try:
            response = self.client.embeddings.create(
                model="text-embedding-3-small",
                input=texts
            )
            return [item.embedding for item in response.data]
        
        except Exception as e:
            raise Exception(f"Error generating embeddings: {str(e)}")
