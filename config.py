import os
from dotenv import load_dotenv

load_dotenv()

MAX_WORKERS = int(os.getenv("MAX_WORKERS", 5))
DEFAULT_LLM_PROVIDER = os.getenv("DEFAULT_LLM_PROVIDER", "openai")

# 메일 분류 카테고리
CATEGORIES = {
    "spam": "스팸 메일 (광고, 피싱 등)",
    "no_reply_needed": "응답 불필요 (뉴스레터, 단순 알림)",
    "decision_needed": "의사 결정 필요 (승인, 복잡한 판단 필요)",
    "no_decision_needed": "의사 결정 불필요 (단순 참조용, 시스템 처리 완료)",
    "auto_reply": "자동 답장 (일정 조율, 단순 감사 인사)"
}

# 데이터 입출력 경로 설정
DATA_DIR = "data"
INBOX_PATH = os.path.join(DATA_DIR, "inbox.json")
SENT_PATH = os.path.join(DATA_DIR, "sent.json")
SPAM_DB_PATH = os.path.join(DATA_DIR, "spam_db.json")
SCHEDULE_PATH = os.path.join(DATA_DIR, "schedule.json")