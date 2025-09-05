import requests
import schedule
import time
import hmac
import hashlib
import base64
import urllib.parse
from get_data import get_trello_data
from analysis import generate_daily_report
from writeto_file import save_and_open_report


# 钉钉机器人配置
ACCESS_TOKEN = "你的钉钉机器人access_token"
SECRET = "你的钉钉机器人secret"  # 安全设置中的签名密钥

# ========== 推送到钉钉 ==========
def send_to_dingtalk(content):
    # 1. 获取时间戳和签名
    timestamp = str(round(time.time() * 1000))
    secret_enc = SECRET.encode('utf-8')
    string_to_sign = '{}\n{}'.format(timestamp, SECRET)
    string_to_sign_enc = string_to_sign.encode('utf-8')
    hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
    sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
    
    # 2. 构建带签名的URL
    webhook_url = f"https://oapi.dingtalk.com/robot/send?access_token={ACCESS_TOKEN}&timestamp={timestamp}&sign={sign}"
    
    # 3. 发送请求
    headers = {"Content-Type": "application/json"}
    data = {
        "msgtype": "text",
        "text": {"content": f"📋 今日日报：\n{content}"}
    }
    resp = requests.post(webhook_url, headers=headers, json=data)
    print("✅ 钉钉推送结果：", resp.text)

# ========== 定时任务 ==========
def job():
    print("⏰ 开始生成日报...")
    # 获取数据
    tasks = get_trello_data()
    # 生成日报
    report = generate_daily_report(tasks)
    # 保存日报
    save_and_open_report(report)
    # 推送日报
    send_to_dingtalk(report)
    print("✅ 日报任务完成！")

# 每天 18:00 推送一次
schedule.every().day.at("17:50").do(job)

print("🟢 日报推送服务已启动，等待定时任务...")
while True:
    schedule.run_pending()
    time.sleep(60)
