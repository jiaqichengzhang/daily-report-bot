from openai import OpenAI
from datetime import datetime  # 使用from导入方式

# 配置 OpenAI API 代理客户端

client = OpenAI(
    api_key="你的OpenAI国内代理的API密钥",
    base_url="https://api.chatanywhere.tech/v1" #  国内代理
)

# 准备要传给GPT 的内容
def format_tasks_for_gpt(tasks):
    content = "### 今日任务完成情况:\n"
    for task in tasks:
        content += f"- 任务: {task['name']}\n  具体内容: {task['desc']}\n"
    return content

# 方法： GPT生成日报分析
def generate_daily_report(tasks):
    formatted_tasks = format_tasks_for_gpt(tasks)
    # 今天的日期，比如2025-09-02
    today = datetime.now().astimezone().isoformat()
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", 
            messages=[
             {
                "role": "system",
                "content": (
                    "你是一个专业的日报生成助手，可以将任务完成情况总结成专业的日报。"
                    "生成的内容要求："
                    "1. 不要包含任务链接；"
                    "2. 任务不能遗漏，要完整覆盖；"
                    "3. 内容要专业、丰富，适合提交给领导；"
                    "4.CSV第一行为表头，表头必须是：日报内容（标题）,完成进度,任务来源,任务状态,创建人,岗位。"
                    "5.日报内容是标题+任务描述的组装内容，用'：'隔开，组装的内容要精炼、但不要有遗漏，控制在40字以内"
                    "6.每一行对应一条日报。"
                    "7.输出时只输出CSV格式，不要代码块，不要额外文字。"
                )
            },
            {
                "role": "user",
                "content": (
                    f"以下是我的今日任务：\n{formatted_tasks}\n，请帮我生成日报 CSV 内容"
                    f"其中：完成进度填'100'，任务来源'计划内任务'，任务状态'完成'，创建人'张三',岗位'开发人员'。"
                )
            }
            ],
            max_tokens=500
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        if "insufficient_quota" in str(e):
            return "错误：OpenAI API 配额不足。请参考 README.md 文件设置有效的 API 密钥。"
        elif "invalid_api_key" in str(e):
            return "错误：无效的 OpenAI API 密钥。请参考 README.md 文件设置有效的 API 密钥。"
        else:
            return f"生成日报时出错：{str(e)}。请参考 README.md 文件获取帮助。"
