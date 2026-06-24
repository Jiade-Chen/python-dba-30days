# ===========================
# Day 4：條件判斷 & 迴圈
# 模擬 DBA 狀態檢查邏輯
# ===========================

db_list = ["EDAP", "EDADB02", "KL", "EDWBI", "EDDEIP"]

# 1. if / elif / else
print("=== 資料庫狀態檢查 ===")
for db in db_list:
    # 模擬不同狀態
    if db == "KL":
        status = "RESTRICTED"
    elif db == "EDDEIP":
        status = "MOUNTED"
    else:
        status = "OPEN"

    # 根據狀態給不同提示
    if status == "OPEN":
        print(f"✅ {db}: {status}")
    elif status == "RESTRICTED":
        print(f"⚠️  {db}: {status} - 請注意！")
    else:
        print(f"❌ {db}: {status} - 異常！")

# 2. 空間使用率檢查
print("\n=== 空間使用率檢查 ===")
tablespaces = [
    {"name": "SYSTEM",  "used_pct": 85},
    {"name": "SYSAUX",  "used_pct": 60},
    {"name": "USERS",   "used_pct": 92},
    {"name": "UNDOTBS", "used_pct": 45},
]

for ts in tablespaces:
    pct = ts["used_pct"]
    name = ts["name"]
    if pct >= 90:
        print(f"🔴 {name}: {pct}% - 緊急擴充！")
    elif pct >= 80:
        print(f"🟡 {name}: {pct}% - 注意觀察")
    else:
        print(f"🟢 {name}: {pct}% - 正常")
        # 3. 統計摘要
print("\n=== 檢查摘要 ===")
critical = [ts for ts in tablespaces if ts["used_pct"] >= 90]
warning  = [ts for ts in tablespaces if 80 <= ts["used_pct"] < 90]
normal   = [ts for ts in tablespaces if ts["used_pct"] < 80]

print(f"🔴 緊急：{len(critical)} 個")
print(f"🟡 警告：{len(warning)} 個")
print(f"🟢 正常：{len(normal)} 個")