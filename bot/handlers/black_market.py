from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text.startswith("!рынок"))
async def cmd_market(message: Message, session):
    await message.answer(
        "🌑 **Чёрный рынок**\n\n"
        "В разработке!\n\n"
        "Скоро здесь можно будет:\n"
        "• Покупать редкие вирусы\n"
        "• Продавать ресурсы\n"
        "• Участвовать в аукционах"
    )
