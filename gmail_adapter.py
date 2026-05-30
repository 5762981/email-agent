import os
import json
import base64
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import config

# 권한 변경: 읽기 + 메일 전송 권한 추가
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly', 'https://www.googleapis.com/auth/gmail.send']

def get_gmail_service():
    """OAuth 2.0 인증 및 서비스 객체 반환"""
    creds = None
    token_path = os.path.join(config.DATA_DIR, 'token.json')
    creds_path = os.path.join(config.DATA_DIR, 'account.json')

    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(creds_path):
                return None
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    return build('gmail', 'v1', credentials=creds)

def fetch_real_emails(max_results=10):
    """읽지 않은 받은 편지함을 가져옵니다."""
    print( "Gmail API 연결 및 안 읽은 메일 동기화 중...")
    service = get_gmail_service()
    if not service:
        print(f"{os.path.join(config.DATA_DIR, 'account.json')} 파일이 없습니다.")
        return False

    results = service.users().messages().list(userId='me', labelIds=['INBOX', 'UNREAD'], maxResults=max_results).execute()
    messages = results.get('messages', [])
    
    email_list = []
    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id'], format='full').execute()
        headers = msg_data['payload']['headers']
        subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), '제목 없음')
        sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), '알 수 없음')
        
        body = ""
        if 'parts' in msg_data['payload']:
            for part in msg_data['payload']['parts']:
                if part['mimeType'] == 'text/plain' and 'data' in part['body']:
                    body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                    break
        elif 'body' in msg_data['payload'] and 'data' in msg_data['payload']['body']:
            body = base64.urlsafe_b64decode(msg_data['payload']['body']['data']).decode('utf-8')

        email_list.append({
            "id": msg['id'], "sender": sender, "subject": subject, "body": body.strip()[:1000]
        })
    
    with open(config.INBOX_PATH, 'w', encoding='utf-8') as f:
        json.dump(email_list, f, ensure_ascii=False, indent=2)
    print(f"실제 메일 {len(email_list)}건 가져오기 완료.")
    return True

def send_real_email(to_email: str, subject: str, body: str) -> str:
    """실제로 구글 메일을 발송합니다."""
    service = get_gmail_service()
    
    if service is None:
        return "메일 발송" # 더미 메일 용
    
    # 이메일 메시지 객체 생성
    message = MIMEText(body)
    message['to'] = to_email
    message['subject'] = subject
    
    # Gmail API 포맷에 맞게 인코딩
    raw_msg = {'raw': base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')}
    
    try:
        sent_message = service.users().messages().send(userId='me', body=raw_msg).execute()
        return f"실제 메일 발송 성공 (ID: {sent_message['id']})"
    except Exception as e:
        return f"메일 발송 실패: {e}"