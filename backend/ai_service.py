import openai
import os
from typing import List, Dict

# For OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

class AIService:
    def __init__(self, provider: str = "openai"):
        self.provider = provider
    
    def summarize_email(self, email_body: str) -> str:
        """Generate summary of email content"""
        if self.provider == "openai":
            return self._summarize_with_openai(email_body)
        else:
            return self._summarize_with_gemini(email_body)
    
    def _summarize_with_openai(self, email_body: str) -> str:
        """Use OpenAI to summarize email"""
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful email assistant. Summarize this email in 1-2 sentences."},
                    {"role": "user", "content": f"Email content:\n{email_body}"}
                ],
                max_tokens=100
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Summary unavailable: {str(e)}"
    
    def generate_reply(self, email_subject: str, email_body: str) -> str:
        """Generate a professional reply"""
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional email assistant. Write a clear, concise, professional reply to this email."},
                    {"role": "user", "content": f"Subject: {email_subject}\n\nContent: {email_body}"}
                ],
                max_tokens=200
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Could not generate reply: {str(e)}"