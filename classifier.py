import json
from langchain_core.prompts import PromptTemplate
from llm import get_llm_chain, EmailClassification
import tools
import config

prompt_template = PromptTemplate.from_template("""
당신은 이메일 분류 및 처리 에이전트입니다. 다음 이메일을 분석하고 아래 카테고리 중 하나로 정확히 분류하세요.
카테고리: spam, no_reply_needed, decision_needed, no_decision_needed, auto_reply

[특별 규칙]
- 미팅이나 일정 제안 메일은 무조건 'auto_reply'로 분류하고, 제안을 수락하는 정중한 답장(reply_body)을 작성하세요.
- 일정이 감지되면 반드시 schedule_title과 schedule_time을 추출하세요.

Sender: {sender}
Subject: {subject}
Body: {body}
""")

def process_single_email(email: dict, provider: str = config.DEFAULT_LLM_PROVIDER) -> dict:
    chain, used_llm = get_llm_chain(provider)
    prompt_val = prompt_template.invoke({"sender": email.get("sender"), "subject": email.get("subject"), "body": email.get("body")})
    
    try:
        classification = chain.invoke(prompt_val)
        if isinstance(classification, str):
            import re
            clean_json = re.sub(r'<think>.*?</think>', '', classification, flags=re.DOTALL).strip()
            classification = EmailClassification(**json.loads(clean_json))
    except Exception as e:
        return {"id": email.get("id"), "category": "error", "action": str(e), "llm": used_llm}

    action_log = ""
    cat = classification.category
    
    if cat == "spam": action_log = tools.register_spam(email["sender"], classification.reason)
    elif cat == "auto_reply": action_log = tools.send_reply(email["sender"], classification.reply_subject, classification.reply_body)
    elif cat == "decision_needed": action_log = "검토함 이동"
    elif cat in ["no_reply_needed", "no_decision_needed"]: action_log = "읽음 처리"
    
    if classification.schedule_time:
        sched_log = tools.update_schedule(classification.schedule_title, classification.schedule_time)
        action_log += f" | {sched_log}"

    return {"id": email.get("id"), "category": cat, "action": action_log, "llm": used_llm}