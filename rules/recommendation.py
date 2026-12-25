"""Формат рекомендации и общие операции над текстом и сроками."""

import calendar
from datetime import date, timedelta
from typing import TypedDict


class Рекомендация(TypedDict):
    рекомендация: str
    срок: str


def пункт(рекомендация: str, срок: str) -> Рекомендация:
    return {"рекомендация": рекомендация, "срок": срок}


def нормализовать(значение: str | None) -> str:
    return (значение or "").strip().casefold().replace("ё", "е")


def дата(значение: date) -> str:
    return значение.strftime("%d.%m.%Y")


def срок_календарных_дней(начало: date, дней: int, пояснение: str) -> str:
    крайняя = начало + timedelta(days=дней)
    return f"{пояснение}: до {дата(крайняя)} включительно"


def добавить_месяцы(исходная: date, месяцы: int) -> date:
    месяц = исходная.month - 1 + месяцы
    год = исходная.year + месяц // 12
    месяц = месяц % 12 + 1
    день = min(исходная.day, calendar.monthrange(год, месяц)[1])
    return date(год, месяц, день)
