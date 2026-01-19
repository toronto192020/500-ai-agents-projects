"""
Notion Integration for AI Agents
Provides tools to interact with Notion databases
"""

from typing import Dict, Any, List, Optional
import os

try:
    from notion_client import Client
    NOTION_AVAILABLE = True
except ImportError:
    NOTION_AVAILABLE = False

class NotionIntegration:
    """Integration with Notion API"""
    
    def __init__(self, api_key: Optional[str] = None):
        if not NOTION_AVAILABLE:
            raise ImportError("notion-client not installed. Run: pip install notion-client")
        
        self.api_key = api_key or os.getenv("NOTION_API_KEY")
        if not self.api_key:
            raise ValueError("NOTION_API_KEY not found in environment")
        
        self.client = Client(auth=self.api_key)
    
    def query_database(
        self,
        database_id: str,
        filter_params: Optional[Dict[str, Any]] = None,
        sorts: Optional[List[Dict[str, str]]] = None,
        page_size: int = 100
    ) -> List[Dict[str, Any]]:
        """Query a Notion database"""
        try:
            query_params = {"page_size": page_size}
            
            if filter_params:
                query_params["filter"] = filter_params
            
            if sorts:
                query_params["sorts"] = sorts
            
            response = self.client.databases.query(
                database_id=database_id,
                **query_params
            )
            
            return response.get("results", [])
        
        except Exception as e:
            raise Exception(f"Error querying Notion database: {str(e)}")
    
    def get_page(self, page_id: str) -> Dict[str, Any]:
        """Get a Notion page by ID"""
        try:
            return self.client.pages.retrieve(page_id=page_id)
        except Exception as e:
            raise Exception(f"Error retrieving Notion page: {str(e)}")
    
    def create_page(
        self,
        database_id: str,
        properties: Dict[str, Any],
        children: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """Create a new page in a database"""
        try:
            page_data = {
                "parent": {"database_id": database_id},
                "properties": properties
            }
            
            if children:
                page_data["children"] = children
            
            return self.client.pages.create(**page_data)
        
        except Exception as e:
            raise Exception(f"Error creating Notion page: {str(e)}")
    
    def update_page(
        self,
        page_id: str,
        properties: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Update a Notion page"""
        try:
            return self.client.pages.update(
                page_id=page_id,
                properties=properties
            )
        except Exception as e:
            raise Exception(f"Error updating Notion page: {str(e)}")
    
    def search(
        self,
        query: str,
        filter_type: Optional[str] = None,
        page_size: int = 100
    ) -> List[Dict[str, Any]]:
        """Search Notion workspace"""
        try:
            search_params = {
                "query": query,
                "page_size": page_size
            }
            
            if filter_type:
                search_params["filter"] = {"property": "object", "value": filter_type}
            
            response = self.client.search(**search_params)
            return response.get("results", [])
        
        except Exception as e:
            raise Exception(f"Error searching Notion: {str(e)}")
    
    def format_database_results(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Format database query results into a simpler structure"""
        formatted = []
        
        for result in results:
            properties = result.get("properties", {})
            formatted_props = {}
            
            for prop_name, prop_data in properties.items():
                prop_type = prop_data.get("type")
                
                if prop_type == "title":
                    formatted_props[prop_name] = "".join(
                        [t.get("plain_text", "") for t in prop_data.get("title", [])]
                    )
                elif prop_type == "rich_text":
                    formatted_props[prop_name] = "".join(
                        [t.get("plain_text", "") for t in prop_data.get("rich_text", [])]
                    )
                elif prop_type == "number":
                    formatted_props[prop_name] = prop_data.get("number")
                elif prop_type == "select":
                    select_data = prop_data.get("select")
                    formatted_props[prop_name] = select_data.get("name") if select_data else None
                elif prop_type == "multi_select":
                    formatted_props[prop_name] = [
                        item.get("name") for item in prop_data.get("multi_select", [])
                    ]
                elif prop_type == "date":
                    date_data = prop_data.get("date")
                    formatted_props[prop_name] = date_data.get("start") if date_data else None
                elif prop_type == "checkbox":
                    formatted_props[prop_name] = prop_data.get("checkbox")
                elif prop_type == "url":
                    formatted_props[prop_name] = prop_data.get("url")
                elif prop_type == "email":
                    formatted_props[prop_name] = prop_data.get("email")
                elif prop_type == "phone_number":
                    formatted_props[prop_name] = prop_data.get("phone_number")
            
            formatted.append({
                "id": result.get("id"),
                "properties": formatted_props,
                "url": result.get("url")
            })
        
        return formatted
