# Idea 16 — Battery indicator display formats

**Создан:** 2026-12-10 · **Родитель:** запрос владельца в чате · **Статус:** в очереди · **Вовне:** планирование

## Goal and acceptance

**Achieve.** The reader can choose how the battery indicator shows the reported charge level or voltage.

- In Percentage mode, the indicator displays the reported charge as a percentage on each refresh.
- In Voltage mode, the indicator displays the measured battery voltage with two digits after the decimal point. A reading of 4,070 mV displays as `4.07 V`.
- In Alternating mode, each successive refresh that displays the indicator switches between percentage and voltage. Three consecutive page turns display alternating formats, with the first and third using the same format.

## Owner request

`[OWNER]` 2026-12-10 21:41 +03:00 · chat

> запрос на фичу - в индикаторе заряда батареи показывать на выбор
>
> 1) Проценты
> 2) Вольты (два знака после точки)
> 3) Попеременно проценты и вольты (с каждым обновлением экрана переключается в другой тип. например, при листании страниц книги)
