"""Структура данных трёх системных операций ЛР3."""

from datetime import date
from typing import TYPE_CHECKING, NotRequired, TypedDict

if TYPE_CHECKING:
    from domain.entities import ДорожнаяКарта
    from rules.recommendation import Рекомендация


class ДанныеГражданина(TypedDict, total=False):
    фио: str | None
    паспортныеДанные: str | None
    датаРождения: date | None


class ОтветыАнкеты(TypedDict, total=False):
    датаВъезда: date | None
    цельПребывания: str | None
    срокПребыванияСуток: int | None
    нуженПатент: bool | None
    ранееПроходилПроцедуры: bool | None
    гражданство: str | None
    высококвалифицированныйСпециалист: bool | None
    членСемьиВКС: bool | None
    участникПрограммыПереселения: bool | None
    ранееСостоялНаУчёте: bool | None
    естьПолис: bool | None
    естьДокументОЯзыке: bool | None
    естьИНН: bool | None
    патентПолучен: bool | None
    датаВыдачиПатента: date | None
    естьТрудовойДоговор: bool | None
    естьРВП: bool | None
    естьВНЖ: bool | None
    планируетПроживаниеБолее3Лет: bool | None


class СведенияАнкеты(ОтветыАнкеты, total=False):
    гражданин: ДанныеГражданина


class РезультатСоздания(TypedDict):
    успешно: bool
    id: str
    переченьОбязательныхСведений: list[str]
    сообщение: str


class РезультатАнкетирования(TypedDict):
    успешно: bool
    id: NotRequired[str]
    сообщение: str
    недостающиеПоля: list[str]
    рекомендации: list["Рекомендация"]


class РезультатФормирования(TypedDict):
    успешно: bool
    сообщение: str
    карта: "ДорожнаяКарта | None"
    недостающиеПоля: NotRequired[list[str]]
    повторно: NotRequired[bool]
