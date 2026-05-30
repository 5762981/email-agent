from mail_store import load_json, save_json
from datetime import datetime
from gmail_adapter import send_real_email
import config

def register_spam(sender: str, reason: str):
    spam_db = load_json(config.SPAM_DB_PATH, dict)
    if sender not in spam_db:
        spam_db[sender] = {"reason": reason, "date": datetime.now().isoformat()}
        save_json(config.SPAM_DB_PATH, spam_db, "spam_db")
    return f"스팸 등록 ({sender})"

def send_reply(to_email: str, subject: str, body: str):
    real_send_result = send_real_email(to_email, subject, body)
    
    sent_db = load_json(config.SENT_PATH, list)
    
    reply_data = {
        "to": to_email, 
        "subject": subject, 
        "body": body, 
        "date": datetime.now().isoformat(),
        "status": "자동 답장 발송 대기"
    }
    
    sent_db.append(reply_data)
    save_json(config.SENT_PATH, sent_db, "sent")
    
    return f" 자동 답장 처리: {real_send_result}"

def update_schedule(title: str, time: str):
    schedule_db = load_json(config.SCHEDULE_PATH, list)
    schedule_db.append({"title": title, "time": time})
    save_json(config.SCHEDULE_PATH, schedule_db, "schedule")
    return f"일정 등록 ({title} at {time})"