# Менеджер задач (FastAPI + Gauge)

## Функционал

- **Создание задачи**: `POST /tasks/`
- **Получение списка задач**: `GET /tasks/`
- **Получение задачи по UUID**: `GET /tasks/{task_uuid}`
- **Обновление задачи**: `PATCH /tasks/{task_uuid}`
- **Удаление задачи**: `DELETE /tasks/{task_uuid}`

Модель задачи включает:

- `uuid`: Уникальный идентификатор
- `title`: Название
- `description`: Описание
- `status`: Статус (`создано`, `в работе`, `завершено`)

## Технологии

- **Бэкенд**: FastAPI, SQLAlchemy
- **База данных**: PostgreSQL
- **Тестирование**: Gauge
- **Контейнеризация**: Docker, Docker Compose
- **Документация API**: Swagger UI / ReDoc

---

## Инструкция по запуску

### 1. Запуск с помощью Docker

1. **Соберите образ:**

   ```bash
   docker-compose up --build
   ```
2. Приложение будет доступно по адресу [http://localhost:8000](http://localhost:8000).
3. Документация API (Swagger) - по адресу [http://localhost:8000/docs](http://localhost:8000/docs).

---

## Тестирование с Gauge

Тесты находятся в директории `tests/`.

1. **Установите Gauge:**
   Следуйте [официальной инструкции](https://docs.gauge.org/getting_started/installing-gauge.html).
2. **Установите плагин для Python:**

   ```bash
   gauge install python
   ```
3. **Запустите тесты:**
   Перед проведением тестов запустите приложение локально или в Docker. Команда для запуска тестов:

   ```bash
   bash -c 'source ./venv/bin/activate && cd tests && gauge run specs'
   ```


```
