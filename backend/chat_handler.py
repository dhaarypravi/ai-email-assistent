from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import re

router = APIRouter(prefix="/chat", tags=["chat"])

class ChatRequest(BaseModel):
    message: str
    user_id: str = None

@router.post("/")
async def handle_chat(request: ChatRequest):
    """Handle chat messages and trigger actions"""
    user_message = request.message.lower().strip()
    
    # Pattern matching for commands
    if any(word in user_message for word in ["email", "inbox", "message"]):
        if any(word in user_message for word in ["show", "display", "get", "fetch"]):
            return {
                "reply": "Fetching your recent emails...",
                "action": "fetch_emails",
                "action_params": {"count": 5}
            }
        
        elif any(word in user_message for word in ["reply", "respond", "answer"]):
            return {
                "reply": "I'll generate replies for your emails. First, let me fetch them...",
                "action": "generate_replies"
            }
        
        elif any(word in user_message for word in ["delete", "remove"]):
            return {
                "reply": "I can help delete emails. Please specify which email you'd like to delete.",
                "action": "delete_email"
            }
    
    # Default response
    return {
        "reply": "I can help you with your emails! Try asking:\n• 'Show my recent emails'\n• 'Generate replies'\n• 'Delete an email'",
        "action": "help"
    }