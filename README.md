# Автотест для сайта only.digital

Данный репозиторий содержит автотест для проверки наличия футера и нескольких элементов в нем на страницах сайта https://only.digital/.

## Используемые инструменты
<div>
<img src="https://user-images.githubusercontent.com/25181517/183423507-c056a6f9-1ba8-4312-a350-19bcbc5a8697.png" title="python" alt="python" width="40" height="40"/>&nbsp
<img src="https://user-images.githubusercontent.com/25181517/184117132-9e89a93b-65fb-47c3-91e7-7d0f99e7c066.png" title="pytest" alt="pytest" width="40" height="40"/>&nbsp
<img src="https://icon.icepanel.io/Technology/svg/Playwrite.svg" title="playwright" alt="pytest" width="40" height="40"/>&nbsp
</div>

## Список автоматизированных тест-кейсов:
1. Проверка наличия футера, кнопки "начать проект" и контакта Telegram на главной странице
2. Проверка наличия футера, кнопки "начать проект" и контакта Telegram на странице "проекты"
3. Проверка наличия футера, кнопки "начать проект" и контакта Telegram на страницу "направления"

## Запуск тестов
<details><summary>1. Склонировать репозиторий</summary>

```
git clone https://github.com/KateVarg/only_tests.git
```
</details>

<details><summary>2. Установить зависимости и запустить тесты</summary>

```
python -m venv .venv
# Linux/Mac
source .venv/bin/activate
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest .
```
</details>
# only_tests
