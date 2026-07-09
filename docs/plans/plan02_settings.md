Настройки CORS хранятся в .env файле и прокидываются в приложение через загрузку .env файла. При деплое это создаст проблемы. Давай settings делать из переменных окружения
В docker-compose указывается путь к .env файлу, а при запуске уже они все подтягиваются в settings.py
Хорошая реализация тут: /home/igor/projects/eqSiteCMS/services/backend/src/settings.py
Давай оттуда ещё возьмём и интегрируем настройки:
debug
swagger_title
workers