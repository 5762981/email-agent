import os
import json
import config

def create_dummy_inbox():
    os.makedirs(config.DATA_DIR, exist_ok=True)
    dummy_emails = [
        {"id": "1", "sender": "casino@spam.com", "subject": "축하합니다!", "body": "100만 달러 당첨! 링크 클릭!"},
        {"id": "2", "sender": "news@tech.com", "subject": "이번 주 IT 뉴스", "body": "새로운 AI 모델 출시 소식입니다."},
        {"id": "3", "sender": "boss@company.com", "subject": "예산안 결재", "body": "워크샵 예산안 검토 부탁합니다."},
        {"id": "4", "sender": "system@app.com", "subject": "백업 완료", "body": "주간 서버 백업이 완료되었습니다."},
        {"id": "5", "sender": "client@biz.com", "subject": "다음 주 화요일 오후 2시 미팅 제안",
    "body": "안녕하세요. 지난번 논의했던 프로젝트 건으로 다음 주 화요일 오후 2시에 줌 미팅을 진행하고 싶습니다. 시간 괜찮으신지 확인 부탁드립니다. 감사합니다."}
    ]
    with open(config.INBOX_PATH, 'w', encoding='utf-8') as f:
        json.dump(dummy_emails, f, ensure_ascii=False, indent=2)
    print(f"더미 메일 5건이 {config.INBOX_PATH}에 생성되었습니다.")

if __name__ == "__main__":
    create_dummy_inbox()