# https://mmmplcholder.pythonanywhere.com/

# Online Store (Django + HTMX)

Современный интернет-магазин, созданный на фреймворке **Django**. Проект реализован с использованием **HTMX** для обеспечения плавного пользовательского опыта без лишних перезагрузок страниц

## Cтек
* **Backend**: Python 3.10 / 3.13, Django 5.1.4
* **Frontend**: HTML5, CSS3, JavaScript (dialog.js), HTMX
* **База данных**: SQLite
* **Деплой**: PythonAnywhere

## 📦 Установка и запуск (локально)
```
   git clone https://github.com/mmmplcholder/online_store.git
   cd online_store

cd OnlineStore
```

Создайте виртуальное окружение и активируйте его
```
python -m venv venv
source venv/bin/activate
```
Установите зависимости
```
pip install -r requirements.txt
```
Создайте в корне проекта .env по обазу .env.example

Запустите миграции и загрузите данные в БД
```
python manage.py migrate
python manage.py loaddata data.json
```
Создайте администратора магазина
```
python manage.py createsuperuser
```
Запустите сервер
```
python manage.py runserver
```
