import json
import os
import threading

file_locks = {
    "spam_db": threading.Lock(),
    "sent": threading.Lock(),
    "schedule": threading.Lock()
}

def load_json(filepath, default_empty=list):
    if not os.path.exists(filepath):
        return default_empty()
    with open(filepath, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return default_empty()

def save_json(filepath, data, lock_key):
    with file_locks[lock_key]:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)