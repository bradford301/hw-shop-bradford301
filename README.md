# hw-shop: онлайн-магазин из учебного проекта

Классы Product / Cart / PercentageCoupon, FixedCoupon / Receipt из ДЗ по ООП,
собранные в пакет с тестами.

## Установка
#### Windows
```
python -m venv .venv            # создать окружение
.venv\Scripts\activate          # включить его в этом терминале
pip install -e .                # установить пакет shop (editable)
```
#### Linux и macOS
```
python3 -m venv .venv          # создать окружение
source .venv/bin/activate      # включить его в этом терминале
pip install -e .               # установить пакет shop (editable)
```
## Тесты
```
pip install pytest ruff         # установить pytest и ruff
pytest -q                       # запустить все тесты
```
## Пример
```
python examples/receipt_demo.py # запустить демо-скрипт
```
```
Товар       Кол-во       Сумма
молоко           4      356.00
хлеб             2       90.00
шоколад          1      120.00
______________________________
Итого:                  566.00
Скидка 15%:             -84.90
К оплате:               481.10
```