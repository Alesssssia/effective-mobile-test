# Effective Mobile Test Task



## 📋 О проекте: 
Простое веб-приложение из двух Docker-контейнеров:
- **backend** — Python HTTP-сервер, отвечает "Hello from Effective Mobile!"
- **nginx** — reverse proxy, принимает запросы на порту 80


## 🗺️ Схема работы:

Пользователь → порт 80 → nginx → backend:8080 → ответ

- Backend доступен только внутри Docker-сети.



## 🔄 Клонировать
git clone https://github.com/Alesssssia/effective-mobile-test.git

cd effective-mobile-test


## ▶️ Запустить
docker-compose up -d


## 🔎Проверить
curl http://localhost

Ожидаемый ответ: `Hello from Effective Mobile!`


## ⛔ Остановить
docker-compose down


## 🛠 Технологии
- Python 3.14 (alpine)
- Nginx (alpine)
- Docker + Docker Compose
    

## 📁 Структура
```
├── backend/
│   ├── Dockerfile
│   └── app.py
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
└── README.md
```
