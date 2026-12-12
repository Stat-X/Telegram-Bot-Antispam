import logging

from aiogram import F, Router
from aiogram.enums import ChatType
from aiogram.types import Message

logger = logging.getLogger(__name__)

router = Router(name="system_messages")

@router.message(F.new_chat_members | F.left_chat_member)
async def delete_system_join(message: Message):
    try:
        await message.delete()
    except Exception:
        logger.exception(
            "Could not delete system message %s in chat %s",
            message.message_id,
            message.chat.id,
        )
    
router_ = Router(name="private_messages")

@router_.message(F.chat.type == ChatType.PRIVATE)
async def block_private_messages(message: Message):
    try:
        await message.delete()
    except Exception:
        logger.exception(
            "Could not delete private message %s in chat %s",
            message.message_id,
            message.chat.id,
        )
