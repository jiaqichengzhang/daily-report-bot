import requests
import json

API_KEY = "你的Trello API密钥"
TOKEN = "你的Trello API令牌"
BOARD_ID = "你的Trello Board ID"

# 方法：获取当天日报的数据
def get_trello_data():
    # 1. 获取Board下的所有List
    url_lists = f"https://api.trello.com/1/boards/{BOARD_ID}/lists"
    query = {"key": API_KEY, "token": TOKEN}
    lists = requests.get(url_lists, params=query).json()

    # 2. 获取第一个List下的Cards
    list_name = lists[0]["name"]
    list_id = lists[0]["id"]  # 取第一个list演示
    url_cards = f"https://api.trello.com/1/lists/{list_id}/cards"
    cards = requests.get(url_cards, params=query).json()

    # 过滤数据，将每一条cover.color等于"black"的数据过滤出，只要name、desc字段
    filtered_cards = []
    for card in cards:
        if card["cover"]["color"] == "black":
            filtered_cards.append(card)
    
    return filtered_cards




