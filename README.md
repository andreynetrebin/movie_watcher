# КиноСмотрители

![moviewatchers](https://github.com/user-attachments/assets/9274ce46-9e84-4af6-8a6a-a7aa29cb2ebd)
Это веб-приложение для обмена информацией о просмотренных фильмах, разработанное с использованием Django и MySQL.

## Содержание

- [Описание](#описание)
- [Технологии](#технологии)
- [Архитектурная диаграмма](#Архитектурная-диаграмма)
- [Доступ](#доступ)
- [Лицензия](#лицензия)

## Описание

Это приложение позволяет пользователям вести личный список фильмов, оперативно получать информацию о том, кто из
сообщества какие фильмы недавно посмотрел или собирается посмотреть, получать рекомендации о кинопремьерах, a также
создавать собственные списки фильмов.

## Технологии

- Python 3.10
- Django 4.0
- MySQL 8.5

## Архитектурная диаграмма

![arch_diagram](https://github.com/user-attachments/assets/91198fcb-e4e2-4700-8758-89fdfb8ac754)

## Доступ

Приложение развернуто на PythonAnywhere. Вы можете получить доступ к нему по следующему URL:
https://moviewatchers.pythonanywhere.com

## Лицензия

Этот проект лицензирован под лицензией MIT.

## Настройки окружения

Конфигурация Django хранится в переменных окружения, а не в редактируемом вручную
`movie_watcher/settings.py`. Это позволяет обновлять код через Git pull и PR,
не перезаписывая настройки конкретного сервера.

Для локальной разработки:

1. Скопируйте `.env.example` в `.env`.
2. Укажите секретный ключ, реквизиты БД и OAuth-ключи.
3. Оставьте `DEBUG=True` и локальные значения БД.

Для PythonAnywhere задайте в серверном `.env`:

```dotenv
DEBUG=False
ALLOWED_HOSTS=moviewatchers.pythonanywhere.com
DB_NAME=moviewatchers$movie_watcher
DB_HOST=moviewatchers.mysql.pythonanywhere-services.com
DB_USER=your_pythonanywhere_mysql_username
DB_PASSWORD=your_mysql_password
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

Сохраните существующие `SECRET_KEY`, OAuth-ключи и другие секреты из серверного
`.env`; не заменяйте весь файл шаблоном и не добавляйте `.env` в Git.
При необходимости SMTP вместо консольной почты настройте `EMAIL_BACKEND`,
`EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_SSL`, `EMAIL_USE_TLS`,
`EMAIL_HOST_USER` и `EMAIL_HOST_PASSWORD`.

Файл `.env.example` содержит список переменных и безопасные примеры значений.
Собранная Django-командой `collectstatic` папка `staticfiles/` также исключена из Git.
