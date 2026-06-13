from aiogram import Router

from bot.handlers import (
    start, lab, pvp, virus, inventory, shop,
    alliance, research, raid, daily, achievements,
    quests, rating, black_market, treatment, admin, help, profile
)


def setup_handlers(router: Router) -> None:
    router.include_router(start.router)
    router.include_router(lab.router)
    router.include_router(pvp.router)
    router.include_router(virus.router)
    router.include_router(inventory.router)
    router.include_router(shop.router)
    router.include_router(alliance.router)
    router.include_router(research.router)
    router.include_router(raid.router)
    router.include_router(daily.router)
    router.include_router(achievements.router)
    router.include_router(quests.router)
    router.include_router(rating.router)
    router.include_router(black_market.router)
    router.include_router(treatment.router)
    router.include_router(admin.router)
    router.include_router(help.router)
    router.include_router(profile.router)
