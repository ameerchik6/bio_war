from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text.startswith("/start"))
async def cmd_start(message: Message):
    pass


@router.message(F.text.startswith("/help"))
async def cmd_help(message: Message):
    pass
