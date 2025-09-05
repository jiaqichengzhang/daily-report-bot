import os

def save_and_open_report(content, filename="cards_report.CSV"):
    # filename是files目录下的文件
    filename = os.path.join("files", filename)
    # 确保files目录存在
    os.makedirs("files", exist_ok=True)

    # 1. 将内容写入文件
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 日报已保存到 {filename}")

    # 2. 自动打开文档（跨平台处理）
    try:
        if os.name == "nt":  # Windows
            os.startfile(filename)
        elif os.name == "posix":  # macOS 或 Linux
            os.system(f"open {filename}")  # macOS
            # os.system(f"xdg-open {filename}")  # Linux
    except Exception as e:
        print("❌ 打开文件失败，请手动打开:", e)


# 示例：将 GPT 生成的日报写入文件
# daily_report = """
# 📋 日报分析
# - 完成任务：写日报脚本
# - 未完成任务：学习 Pandas
# - 效率分析：今日任务完成率 50%，需加强时间管理。
# """

# save_and_open_report(daily_report)
