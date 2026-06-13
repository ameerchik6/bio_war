from bot.utils.formulas import calculate_exp_level, calculate_level_title


def format_user_profile(user, lab, disease=None) -> str:
    level = calculate_exp_level(user.experience)
    title = calculate_level_title(level)
    text = (
        f"🧬 **Профиль игрока**\n\n"
        f"👤 {user.first_name or user.username or 'Игрок'}\n"
        f"📊 Ранг: {title} (Ур. {level})\n\n"
        f"🔬 Лаборатория: {lab.level} ур.\n"
        f"🦠 Патогены: {user.pathogens}\n"
        f"💰 Монеты: {user.coins}\n"
        f"🧬 Биоматериал: {user.biomaterial}\n"
        f"💎 Кристаллы: {user.crystals}\n"
        f"⭐ Опыт: {user.experience}\n\n"
        f"⚔️ Атака: {user.attack_level}\n"
        f"🛡️ Защита: {user.defense_level}\n"
        f"🏆 Победы: {user.wins} | Поражения: {user.losses}\n"
        f"🦠 Заражений: {user.infections_count}\n"
    )
    if disease:
        text += (
            f"\n🤒 **Болезнь:** {disease.disease_type}\n"
            f"📉 Производство: -{disease.production_reduction}%\n"
            f"📉 Защита: -{disease.defense_reduction}%\n"
            f"📉 Доход: -{disease.income_reduction}%\n"
            f"⏰ До: {disease.expires_at.strftime('%d.%m %H:%M')}\n"
        )
    return text


def format_lab_info(user, lab, disease_reduction=0, disease=None) -> str:
    from bot.utils.formulas import calculate_production_rate
    rate = calculate_production_rate(lab.level, disease_reduction)
    level = calculate_exp_level(user.experience)
    title = calculate_level_title(level)
    text = (
        f"🔬 **Лаборатория** (Ур. {lab.level})\n\n"
        f"📊 Ранг: {title} (Ур. {level})\n"
        f"🦠 Патогены: {user.pathogens}\n"
        f"⚡ Производство: {rate}/час\n\n"
        f"💰 Монеты: {user.coins}\n"
        f"🧬 Биоматериал: {user.biomaterial}\n"
        f"💎 Кристаллы: {user.crystals}\n"
        f"⭐ Опыт: {user.experience}\n\n"
        f"⚔️ Атака: {user.attack_level}\n"
        f"🛡️ Защита: {user.defense_level}\n"
        f"🏆 Победы: {user.wins} | Поражения: {user.losses}\n"
    )
    if disease:
        text += (
            f"\n🤒 **Болезнь:** {disease.disease_type}\n"
            f"📉 Производство: -{disease.production_reduction}%\n"
            f"📉 Защита: -{disease.defense_reduction}%\n"
            f"📉 Доход: -{disease.income_reduction}%\n"
            f"⏰ До: {disease.expires_at.strftime('%d.%m %H:%M')}\n"
        )
    return text


def format_virus_inventory(viruses) -> str:
    if not viruses:
        return "🦠 У вас нет вирусов."
    text = "🦠 **Ваши вирусы:**\n\n"
    for uv in viruses:
        text += f"• {uv.virus_type.name} ({uv.virus_type.rarity}): {uv.quantity}\n"
    return text


def format_inventory(items) -> str:
    if not items:
        return "📦 Инвентарь пуст."
    text = "📦 **Инвентарь:**\n\n"
    for inv in items:
        text += f"• {inv.item.name}: {inv.quantity}\n"
    return text


def format_shop(items) -> str:
    if not items:
        return "🏪 **Магазин:**\n\nТовары отсутствуют."
    text = "🏪 **Магазин:**\n\n"
    for item in items:
        desc = f"\n  {item.description}" if item.description else ""
        text += f"#{item.id} • {item.name} — {item.price} монет{desc}\n\n"
    text += "Купить: `!купить <номер>` | Продать: `!продать <номер>`"
    return text


def format_top_users(users) -> str:
    text = "🏆 **Топ игроков:**\n\n"
    for i, user in enumerate(users, 1):
        level = calculate_exp_level(user.experience)
        text += f"{i}. {user.first_name or user.username} — Ур. {level} | {user.experience} опыта\n"
    return text


def format_alliance_info(alliance, members) -> str:
    text = (
        f"🏴 **Альянс: {alliance.name}**\n\n"
        f"👑 Лидер: {alliance.leader_id}\n"
        f"👥 Участников: {len(members)}\n"
        f"⭐ Очки: {alliance.total_score}\n\n"
        f"**Участники:**\n"
    )
    for m in members:
        text += f"• {m.user_id} ({m.role})\n"
    return text


def format_raid_info(raid, damages) -> str:
    text = (
        f"🐉 **Рейд-босс: {raid.name}**\n\n"
        f"❤️ HP: {raid.current_hp}/{raid.max_hp}\n"
        f"💰 Награда: {raid.reward_coins} монет\n\n"
        f"**Урон:**\n"
    )
    for d in sorted(damages, key=lambda x: x.damage, reverse=True)[:10]:
        text += f"• Игрок {d.user_id}: {d.damage} урона\n"
    return text


def format_research_list(researches, user_researches) -> str:
    text = "📚 **Исследования:**\n\n"
    completed_ids = {ur.research_id for ur in user_researches if ur.completed}
    in_progress_ids = {ur.research_id for ur in user_researches if not ur.completed}
    for r in researches:
        if r.id in completed_ids:
            status = "✅"
        elif r.id in in_progress_ids:
            status = "⏳"
        else:
            status = "🔒"
        text += f"{status} {r.name} — {r.cost} монет | {r.time_hours}ч\n"
    return text
