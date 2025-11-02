from datetime import datetime

def _timestamp():
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

def log_info(msg: str):
    print(f"[INFO] {_timestamp()} | {msg}")

def log_warn(msg: str):
    print(f"\033[33m[WARN] {_timestamp()} | {msg}\033[0m")

def log_error(msg: str):
    print(f"\033[31m[ERROR] {_timestamp()} | {msg}\033[0m")

def log_success(msg: str):
    print(f"\033[92m[OK] {_timestamp()} | {msg}\033[0m")
