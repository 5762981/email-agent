import concurrent.futures
import time
from mail_store import load_json
from classifier import process_single_email
import config

def run_orchestrator():
    emails = load_json(config.INBOX_PATH, list)
    if not emails:
        print("📭 처리할 새로운 메일이 없습니다.")
        return

    print(f"\n총 {len(emails)}개 메일 병렬 처리 시작 (AI: {config.DEFAULT_LLM_PROVIDER}, 워커: {config.MAX_WORKERS})")
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=config.MAX_WORKERS) as executor:
        futures = {executor.submit(process_single_email, email, config.DEFAULT_LLM_PROVIDER): email for email in emails}
        
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            print(f"[{res['id']}] {res['category'].ljust(18)} | {res['action']} ({res['llm']})")
                
    print(f"처리 완료! (소요 시간: {time.time() - start_time:.2f}초)\n")