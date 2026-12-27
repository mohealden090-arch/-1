import time
import requests

TOKEN = "9043931146:AAFNgp7f7wvTFFxDrw6kIXz_eWOL8bWDvBk"  # ضع التوكن هنا
URL = f"https://api.telegram.org/bot{TOKEN}/"


def get_updates(offset):
  response = requests.get(f"{URL}getUpdates?offset={offset}")
  return response.json()


def send_message(chat_id, text):
  requests.post(f"{URL}sendMessage", data={"chat_id": chat_id, "text": text})


def main():
  print("البوت يعمل الآن...")
  last_update_id = 0
  while True:
    data = get_updates(last_update_id + 1)
    if "result" in data:
      for update in data["result"]:
        last_update_id = update["update_id"]
        chat_id = update["message"]["chat"]["id"]
        text = update["message"].get("text")
        if text:
          send_message(chat_id, f"أهلاً بك! لقد أرسلت: {text}")
    time.sleep(1)


if __name__ == "__main__":
  main()
