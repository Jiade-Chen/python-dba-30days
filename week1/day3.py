# ===========================
# Day 3：Python 資料型別
# DBA 視角對照學習
# ===========================

# 1. 字串 str（VARCHAR2）
db_name = "EDAP"
status = "OPEN"
print(f"資料庫：{db_name}，狀態：{status}")

# 2. 整數 int（NUMBER）
sid = 100
port = 1521
print(f"SID：{sid}，Port：{port}")

# 3. 浮點數 float（NUMBER with decimal）
space_used_pct = 78.5
print(f"空間使用率：{space_used_pct}%")

# 4. 布林值 bool（Y/N 的概念）
is_open = True
is_restricted = False
print(f"是否開啟：{is_open}，是否限制模式：{is_restricted}")

# 5. List（多列資料，像查詢結果）
db_list = ["EDAP", "EDADB02", "KL", "EDWBI"]
print(f"資料庫清單：{db_list}")
print(f"第一個：{db_list[0]}")   # index 從 0 開始
print(f"共幾個：{len(db_list)}")

# 6. Dict（一筆 row，欄位名稱對應值）
session = {
    "sid": 100,
    "username": "SYS",
    "status": "ACTIVE",
    "machine": "dbserver01"
}
print(f"使用者：{session['username']}，機器：{session['machine']}")

# ===========================
# 進階：List of Dict
# 就像 SELECT 多筆結果
# ===========================

sessions = [
    {"sid": 100, "username": "SYS",   "status": "ACTIVE"},
    {"sid": 101, "username": "HR",    "status": "INACTIVE"},
    {"sid": 102, "username": "SCOTT", "status": "ACTIVE"},
]

# 印出每一筆（像 for loop 跑查詢結果）
for row in sessions:
    print(f"SID {row['sid']} | {row['username']} | {row['status']}")