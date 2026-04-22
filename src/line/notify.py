import os
import logging
from linebot.v3.messaging import (
    Configuration,
    ApiClient,
    MessagingApi,
    PushMessageRequest,
    TextMessage,
)
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)


def send_message(text: str):
    token = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
    user_id = os.getenv("LINE_USER_ID")

    if not token or not user_id:
        logger.warning("LINE_CHANNEL_ACCESS_TOKEN หรือ LINE_USER_ID ยังไม่ได้ตั้งค่า")
        return

    try:
        config = Configuration(access_token=token)
        with ApiClient(config) as client:
            api = MessagingApi(client)
            api.push_message(
                PushMessageRequest(
                    to=user_id,
                    messages=[TextMessage(text=text)],
                )
            )
    except Exception as e:
        logger.error(f"LINE send error: {e}")
