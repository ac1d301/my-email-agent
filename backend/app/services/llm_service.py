"""LLM Service for Google Gemini integration."""
import os
import json
from typing import Optional, Dict, Any
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


class LLMService:
    """
    Service for interacting with Google Gemini LLM.
    Handles all LLM API calls with error handling and graceful degradation.
    """
    
    def __init__(self):
        """Initialize Gemini client."""
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = None
        
        if self.api_key and self.api_key != "your_gemini_api_key_here":
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                print("✅ LLM Service initialized with Google Gemini API")
            except Exception as e:
                print(f"⚠️  Failed to initialize Gemini client: {e}")
                self.model = None
        else:
            print("⚠️  No valid Gemini API key found. LLM features will be disabled.")
    
    def is_available(self) -> bool:
        """Check if LLM service is available."""
        return self.model is not None
    
    def call_llm(
        self,
        prompt: str,
        system_message: str = "You are a helpful email assistant.",
        temperature: float = 0.7,
        max_tokens: int = 500,
        response_format: str = "json"
    ) -> Optional[Dict[str, Any]]:
        """
        Call Google Gemini LLM with given prompt.
        
        Args:
            prompt: User prompt/question
            system_message: System context (prepended to prompt)
            temperature: Creativity (0-1)
            max_tokens: Max response length
            response_format: "json" or "text"
            
        Returns:
            Parsed response dict (if JSON) or text string, or None on error
        """
        if not self.is_available():
            print("⚠️  LLM service not available")
            return None
        
        try:
            # Combine system message and prompt
            full_prompt = f"{system_message}\n\n{prompt}"
            
            # Add JSON instruction if needed
            if response_format == "json":
                full_prompt += "\n\nRespond ONLY with valid JSON. Do not include any markdown formatting or code blocks."
            
            # Configure generation
            generation_config = genai.types.GenerationConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
            )
            
            # Generate response
            response = self.model.generate_content(
                full_prompt,
                generation_config=generation_config
            )
            
            content = response.text
            
            # Parse JSON if requested
            if response_format == "json":
                try:
                    # Clean up markdown code blocks if present
                    content = content.strip()
                    if content.startswith("```json"):
                        content = content[7:]
                    if content.startswith("```"):
                        content = content[3:]
                    if content.endswith("```"):
                        content = content[:-3]
                    content = content.strip()
                    
                    return json.loads(content)
                except json.JSONDecodeError as e:
                    print(f"⚠️  Failed to parse JSON response: {content[:200]}")
                    # Try to extract JSON from text
                    try:
                        import re
                        json_match = re.search(r'\{.*\}', content, re.DOTALL)
                        if json_match:
                            return json.loads(json_match.group())
                    except:
                        pass
                    return {"error": "Invalid JSON response", "raw": content[:200]}
            
            return {"text": content}
            
        except Exception as e:
            print(f"❌ LLM call failed: {e}")
            return None
    
    def categorize_email(self, email_content: str, prompt_template: str) -> Optional[str]:
        """
        Categorize email using LLM.
        
        Args:
            email_content: Email subject + body
            prompt_template: Categorization prompt
            
        Returns:
            Category string or None
        """
        full_prompt = f"{prompt_template}\n\nEmail:\n{email_content}"
        
        result = self.call_llm(
            prompt=full_prompt,
            system_message="You are an expert email categorizer. Always respond with valid JSON.",
            response_format="json"
        )
        
        if result and "category" in result:
            return result["category"]
        return None
    
    def extract_action_items(self, email_content: str, prompt_template: str) -> Optional[list]:
        """
        Extract action items from email using LLM.
        
        Args:
            email_content: Email subject + body
            prompt_template: Action item extraction prompt
            
        Returns:
            List of action items or None
        """
        full_prompt = f"{prompt_template}\n\nEmail:\n{email_content}"
        
        result = self.call_llm(
            prompt=full_prompt,
            system_message="You are an expert at identifying tasks and action items. Always respond with valid JSON.",
            response_format="json"
        )
        
        if result:
            # Handle both single task and multiple tasks
            if "task" in result:
                return [result]
            elif "tasks" in result:
                return result["tasks"]
            elif "action_items" in result:
                return result["action_items"]
        
        return []
    
    def generate_reply(self, email_content: str, prompt_template: str) -> Optional[Dict[str, str]]:
        """
        Generate email reply using LLM.
        
        Args:
            email_content: Original email subject + body
            prompt_template: Reply generation prompt
            
        Returns:
            Dict with 'subject' and 'body' or None
        """
        full_prompt = f"{prompt_template}\n\nOriginal Email:\n{email_content}"
        
        result = self.call_llm(
            prompt=full_prompt,
            system_message="You are a professional email writer. Always respond with valid JSON.",
            response_format="json"
        )
        
        if result and "subject" in result and "body" in result:
            return result
        return None
    
    def chat(self, user_query: str, context: str = "") -> str:
        """
        Chat with agent about emails.
        
        Args:
            user_query: User's question
            context: Email context or additional info
            
        Returns:
            Agent's response text
        """
        prompt = f"{context}\n\nUser Query: {user_query}" if context else user_query
        
        result = self.call_llm(
            prompt=prompt,
            system_message="You are an intelligent email productivity assistant. Help users manage their inbox.",
            response_format="text",
            temperature=0.8
        )
        
        if result and "text" in result:
            return result["text"]
        
        return "I'm sorry, I couldn't process your request at the moment."


# Singleton instance
llm_service = LLMService()
