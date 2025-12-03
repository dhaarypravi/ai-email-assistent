from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import base64
import email
from typing import List, Dict

class GmailService:
    def __init__(self, credentials: Credentials):
        self.service = build('gmail', 'v1', credentials=credentials)
    
    def get_recent_emails(self, max_results: int = 5) -> List[Dict]:
        """Get recent emails from inbox"""
        try:
            # List messages
            results = self.service.users().messages().list(
                userId='me',
                maxResults=max_results,
                labelIds=['INBOX']
            ).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for msg in messages:
                # Get full message
                message = self.service.users().messages().get(
                    userId='me',
                    id=msg['id'],
                    format='full'
                ).execute()
                
                # Parse email
                email_data = self._parse_email(message)
                emails.append(email_data)
            
            return emails
            
        except HttpError as error:
            print(f'An error occurred: {error}')
            return []
    
    def _parse_email(self, message) -> Dict:
        """Parse Gmail message to readable format"""
        headers = message['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
        sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
        
        # Get body
        body = ""
        if 'parts' in message['payload']:
            for part in message['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    break
        elif 'body' in message['payload'] and 'data' in message['payload']['body']:
            body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode('utf-8')
        
        return {
            'id': message['id'],
            'threadId': message['threadId'],
            'snippet': message.get('snippet', ''),
            'subject': subject,
            'sender': sender,
            'body': body[:500] + '...' if len(body) > 500 else body,
            'date': message['internalDate']
        }
    
    def send_email(self, to: str, subject: str, body: str) -> bool:
        """Send an email"""
        try:
            message = email.message.EmailMessage()
            message.set_content(body)
            
            message['To'] = to
            message['Subject'] = subject
            
            encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
            
            self.service.users().messages().send(
                userId='me',
                body={'raw': encoded_message}
            ).execute()
            
            return True
            
        except HttpError as error:
            print(f'Error sending email: {error}')
            return False
    
    def delete_email(self, email_id: str) -> bool:
        """Delete an email"""
        try:
            self.service.users().messages().delete(
                userId='me',
                id=email_id
            ).execute()
            return True
        except HttpError as error:
            print(f'Error deleting email: {error}')
            return False