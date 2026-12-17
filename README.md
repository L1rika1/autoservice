# Запись в автосервис

Веб-приложение на Python и Django для записи клиентов в автосервис.

## Возможности

- главная страница, прайс-лист и контакты;
- список записей и страница одной записи;
- добавление, изменение и удаление записей;
- проверка телефона и даты на сервере.

## Запуск (Windows)

Нужны Python 3.10–3.14 и Git. Команды вводятся в PowerShell.

```
git clone https://github.com/L1rika1/autoservice.git
cd autoservice
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/

Услуги добавляются в базу автоматически при `migrate`.
Чтобы менять их через админку (/admin/), создайте администратора:
`python manage.py createsuperuser`

## Устройство

- `booking/models.py`: модели услуги (Service) и записи (Booking);
- `booking/forms.py`: форма и проверки;
- `booking/views.py`: обработка страниц;
- `booking/templates` и `booking/static`: HTML, CSS и фон;
- `config/urls.py`: адреса.