# Той Invite

Django-лендинг для каталога сайтов-приглашений: свадьба, день рождения, кыз узатуу, юбилей и другие события.

## Локальный запуск

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_content
.venv/bin/python manage.py runserver 127.0.0.1:8000
```

Главная страница: http://127.0.0.1:8000/

Админка: http://127.0.0.1:8000/admin/

## Создать администратора

```bash
.venv/bin/python manage.py createsuperuser
```

## Что управляется из админки

- Настройки сайта: логотип, главный текст, WhatsApp, показатели, футер.
- Слайды главного экрана.
- Преимущества.
- Категории каталога.
- Карточки демо с ценой, ссылкой, бейджем и порядком.
- Шаги блока “Как заказать”.

## Подготовка статики

```bash
.venv/bin/python manage.py collectstatic --noinput
```

## Деплой на Vercel

Vercel умеет определять Django-проект по `manage.py`, поэтому отдельный `vercel.json` не нужен.

1. Создать PostgreSQL базу, например Neon или Supabase.
2. Создать GitHub-репозиторий и запушить проект.
3. В Vercel нажать `Add New...` -> `Project` и импортировать GitHub-репозиторий.
4. В `Settings` -> `Environment Variables` добавить:

```text
DJANGO_SECRET_KEY=секретный-ключ
DJANGO_DEBUG=0
DJANGO_ALLOWED_HOSTS=.vercel.app,ваш-домен.kg
DATABASE_URL=postgresql://USER:PASSWORD@HOST/DBNAME
```

### Реклама Google AdSense

После одобрения сайта в AdSense добавьте в Vercel:

```text
GOOGLE_ADSENSE_CLIENT=ca-pub-XXXXXXXXXXXXXXX
GOOGLE_ADSENSE_SLOT=1234567890
```

Для автоматизированных объявлений достаточно `GOOGLE_ADSENSE_CLIENT`. `GOOGLE_ADSENSE_SLOT` нужен только если вы создаете отдельный ручной рекламный блок. Если `GOOGLE_ADSENSE_CLIENT` не задан, код AdSense не подключается.

Для сайта `kel-toy.vercel.app` сейчас используйте:

```text
GOOGLE_ADSENSE_CLIENT=ca-pub-7306515532235169
```

После деплоя `/ads.txt` будет доступен по адресу `https://kel-toy.vercel.app/ads.txt`.

5. После первого деплоя выполнить миграции на production-базе локально:

```bash
DATABASE_URL='postgresql://USER:PASSWORD@HOST/DBNAME' DJANGO_DEBUG=0 .venv/bin/python manage.py migrate
DATABASE_URL='postgresql://USER:PASSWORD@HOST/DBNAME' DJANGO_DEBUG=0 .venv/bin/python manage.py seed_content
DATABASE_URL='postgresql://USER:PASSWORD@HOST/DBNAME' DJANGO_DEBUG=0 .venv/bin/python manage.py createsuperuser
```
update 
