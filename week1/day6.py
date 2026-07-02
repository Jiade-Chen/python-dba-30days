# ===========================
# Day 6：讀寫檔案
# 讀 alert.log，篩選 ORA- 錯誤
# ===========================

# 1. 讀取 log 檔
def read_log(filepath):
    with open(filepath, "r") as f:
        lines = f.readlines()
    print(f"📄 共讀取 {len(lines)} 行")
    return lines

# 2. 篩選 ORA- 錯誤
def filter_ora_errors(lines):
    errors = [line.strip() for line in lines if "ORA-" in line]
    return errors

# 3. 寫出報告
def write_report(errors, output_path):
    with open(output_path, "w") as f:
        f.write("=== ORA 錯誤報告 ===\n")
        f.write(f"共發現 {len(errors)} 筆錯誤\n\n")
        for i, err in enumerate(errors, 1):
            f.write(f"{i}. {err}\n")
    print(f"✅ 報告已寫出：{output_path}")

# ===========================
# 主程式
# ===========================
log_file    = "week1/alert_mock.log"
report_file = "week1/ora_report.txt"

lines  = read_log(log_file)
errors = filter_ora_errors(lines)

print(f"\n=== 發現以下 ORA 錯誤 ===")
for err in errors:
    print(f"  ❌ {err}")

write_report(errors, report_file)