# ===========================
# Day 5：函式 Function
# 把 DBA 檢查邏輯封裝起來
# ===========================

# 1. 基本函式：判斷 DB 狀態
def check_db_status(db_name, status):
    if status == "OPEN":
        return f"✅ {db_name}: {status}"
    elif status == "RESTRICTED":
        return f"⚠️  {db_name}: {status} - 請注意！"
    else:
        return f"❌ {db_name}: {status} - 異常！"

# 2. 函式：判斷空間等級
def check_space(name, used_pct):
    if used_pct >= 90:
        return f"🔴 {name}: {used_pct}% - 緊急擴充！"
    elif used_pct >= 80:
        return f"🟡 {name}: {used_pct}% - 注意觀察"
    else:
        return f"🟢 {name}: {used_pct}% - 正常"

# 3. 函式：產生摘要
def print_summary(tablespaces):
    critical = [ts for ts in tablespaces if ts["used_pct"] >= 90]
    warning  = [ts for ts in tablespaces if 80 <= ts["used_pct"] < 90]
    normal   = [ts for ts in tablespaces if ts["used_pct"] < 80]
    print("\n=== 檢查摘要 ===")
    print(f"🔴 緊急：{len(critical)} 個")
    print(f"🟡 警告：{len(warning)} 個")
    print(f"🟢 正常：{len(normal)} 個")

# ===========================
# 主程式：呼叫函式
# ===========================

print("=== 資料庫狀態檢查 ===")
db_list = [
    {"name": "EDAP",    "status": "OPEN"},
    {"name": "EDADB02", "status": "OPEN"},
    {"name": "KL",      "status": "RESTRICTED"},
    {"name": "EDDEIP",  "status": "MOUNTED"},
]
for db in db_list:
    print(check_db_status(db["name"], db["status"]))

print("\n=== 空間使用率檢查 ===")
tablespaces = [
    {"name": "SYSTEM",  "used_pct": 85},
    {"name": "SYSAUX",  "used_pct": 60},
    {"name": "USERS",   "used_pct": 92},
    {"name": "UNDOTBS", "used_pct": 45},
]
for ts in tablespaces:
    print(check_space(ts["name"], ts["used_pct"]))

print_summary(tablespaces)