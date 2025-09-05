# 自动化日报生成系统
通过 **Python + Trello API + ChatGPT + 钉钉机器人 + Windows 任务计划程序** 实现全自动日报生成与推送。

## ✨ 功能特性
- 从 **Trello** 获取当日任务
- 利用 **ChatGPT** 总结生成规范的日报（CSV 格式）
- 自动写入本地 CSV 文件
- 通过 **钉钉机器人** 推送日报到群聊
- 配置 **Windows 任务计划程序** 实现每天定时推送

## 📂 项目结构
├── get_data.py # 从 Trello 拉取任务
├── analysis.py # 调用 GPT 生成日报
├── writeto_file.py # 保存日报到 CSV
├── daily_report.py # 主程序，调度 & 推送钉钉
├── files/ # 存放生成的 CSV 报告
└── README.md # 项目说明

## 🔧 启动项目
```bash
python daily_report.py # 执行调度 & 推送钉钉
```
