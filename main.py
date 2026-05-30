import dummy_data
from gmail_adapter import fetch_real_emails
from orchestrator import run_orchestrator

def main():
    print("=== AI 이메일 멀티에이전트 시스템 ===")
    choice = input("1. 더미 메일로 테스트\n2. 실제 Gmail 연동\n번호를 선택하세요: ")

    if choice == '1':
        dummy_data.create_dummy_inbox()
    elif choice == '2':
        success = fetch_real_emails()
        if not success:
            print("데이터를 가져오지 못해 시스템을 종료합니다.")
            return
    else:
        print("잘못된 입력입니다.")
        return
        
    # 데이터 준비가 끝나면 오케스트레이터 실행
    run_orchestrator()

if __name__ == "__main__":
    main()