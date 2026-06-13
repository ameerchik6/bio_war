from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger
from bot.scheduler.jobs import (
    collect_pathogens_job,
    spawn_raid_job,
    reset_daily_quests_job,
)


def setup_scheduler() -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()

    scheduler.add_job(
        collect_pathogens_job,
        IntervalTrigger(minutes=30),
        id="collect_pathogens",
        name="Collect pathogen production",
    )

    scheduler.add_job(
        spawn_raid_job,
        CronTrigger(hour=0, minute=0),
        id="spawn_raid",
        name="Spawn daily raid boss",
    )

    scheduler.add_job(
        reset_daily_quests_job,
        CronTrigger(hour=0, minute=0),
        id="reset_quests",
        name="Reset daily quests",
    )

    return scheduler
