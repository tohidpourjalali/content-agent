# tools/telegram_tool.py
import requests
from langchain.tools import tool
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_ID

BASE_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"


@tool
def send_text_message(message: str) -> str:
    """Send a text message to the Telegram channel.
    Args:
        message: The text content to send.
    Returns:
        Success or error message.
    """
    url = f"{BASE_URL}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHANNEL_ID,
        "text": message,
        "parse_mode": "Markdown",
    }
    try:
        response = requests.post(url, json=payload, timeout=30)
        result = response.json()
        if result.get("ok"):
            return "Message sent successfully to Telegram channel."
        else:
            return f"Failed: {result.get('description', 'Unknown error')}"
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def send_photo_message(photo_url: str, caption: str) -> str:
    """Send a photo with caption to the Telegram channel.
    Args:
        photo_url: Direct URL of the image.
        caption: Text caption below the image (max 1024 chars).
    Returns:
        Success or error message.
    """
    url = f"{BASE_URL}/sendPhoto"
    if len(caption) > 1024:
        caption = caption[:1021] + "..."
    payload = {
        "chat_id": TELEGRAM_CHANNEL_ID,
        "photo": photo_url,
        "caption": caption,
        "parse_mode": "Markdown",
    }
    try:
        response = requests.post(url, json=payload, timeout=30)
        result = response.json()
        if result.get("ok"):
            return "Photo sent successfully to Telegram channel."
        else:
            return f"Failed: {result.get('description', 'Unknown error')}"
    except Exception as e:
        return f"Error: {str(e)}"