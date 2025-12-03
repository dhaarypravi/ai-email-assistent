from fastapi import APIRouter, HTTPException, Depends
from gmail_service import GmailService
from ai_service import AIService
from typing import List, Dict
import json

router = APIRouter(prefix="/emails", tags=["emails"])

# This would normally have authentication
@router.get("/recent")
async def get_recent_emails(count: int = 5):
    """Get recent emails with AI summaries"""
    # In real app, get credentials from session
    # For now, return mock data
    return {
        "emails": [
            {
                "id": "1",
                "subject": "Welcome to our service",
                "sender": "support@example.com",
                "summary": "This is an AI-generated summary of the welcome email.",
                "date": "2024-01-15"
            }
        ]
    }

@router.post("/{email_id}/reply")
async def generate_reply(email_id: str):
    """Generate AI reply for specific email"""
    ai_service = AIService()
    reply = ai_service.generate_reply(
        "Sample Subject",
        "Sample email content"
    )
    
    return {
        "email_id": email_id,
        "generated_reply": reply
    }

@router.delete("/{email_id}")
async def delete_email(email_id: str):
    """Delete an email"""
    return {
        "success": True,
        "message": f"Email {email_id} deleted successfully"
    }