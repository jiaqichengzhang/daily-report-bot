from analysis import generate_daily_report
from get_data import get_trello_data
from writeto_file import save_and_open_report

# 获取数据
tasks = get_trello_data()
# 生成日报
report = generate_daily_report(tasks)
save_and_open_report(report)