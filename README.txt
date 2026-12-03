КАК ЗАПУСТИТЬ НА RENDER:
1. Распакуй этот архив.
2. Залей файлы (app.py, requirements.txt и папку templates) на GitHub в новый репозиторий.
3. На Render.com нажми New -> Web Service -> выбери репозиторий.
4. Build Command: pip install -r requirements.txt
5. Start Command: gunicorn --worker-class eventlet -w 1 app:app
6. После деплоя скидывай ссылку друзьям — любой вводит ник и сразу пишет в общий чат!
