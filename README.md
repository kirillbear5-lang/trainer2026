# 🖥️ CodeTrainer

Сайт-тренажёр для учеников: задачи по программированию, спидран и клавиатурный тренажёр.

## Стек
- **Backend:** Flask + SQLAlchemy + Flask-Migrate
- **Database:** PostgreSQL
- **Auth:** Flask-Login + bcrypt
- **Code execution:** subprocess (изолированный)
- **Deploy:** Railway

---

## 🚀 Деплой на Railway

### 1. Подготовь репозиторий
```bash
git init
git add .
git commit -m "Initial commit"
```

### 2. Создай проект на Railway
1. Зайди на [railway.app](https://railway.app)
2. **New Project → Deploy from GitHub repo**
3. Подключи свой репозиторий

### 3. Добавь PostgreSQL
1. В проекте нажми **+ New → Database → Add PostgreSQL**
2. Railway автоматически добавит `DATABASE_URL` в переменные окружения

### 4. Добавь переменные окружения
В разделе **Variables** добавь:
```
SECRET_KEY = <любой длинный случайный ключ>
```

### 5. Готово!
Railway сам:
- Установит зависимости из `requirements.txt`
- Запустит `flask db upgrade` (создаст таблицы)
- Запустит `flask seed` (добавит тестовые данные)
- Запустит `gunicorn run:app`

---

## 💻 Локальный запуск

```bash
# Установи зависимости
pip install -r requirements.txt

# Создай .env файл
cp .env.example .env
# Отредактируй .env - укажи DATABASE_URL

# Создай таблицы и seed-данные
flask --app run db init
flask --app run db migrate -m "init"
flask --app run db upgrade
flask --app run seed

# Запусти
python run.py
```

---

## 👨‍🏫 Аккаунт учителя (после seed)
- **Логин:** `teacher`
- **Пароль:** `teacher123`

Войди и перейди в **Панель учителя** чтобы добавить задачи и тексты для печати.

---

## 📁 Структура
```
trainer/
├── app/
│   ├── __init__.py       # App factory
│   ├── models.py         # DB models
│   ├── main.py           # Dashboard, landing
│   ├── auth/             # Login / Register
│   ├── tasks/            # Programming tasks
│   ├── speed/            # Speed coding
│   ├── typing/           # Keyboard trainer
│   ├── admin/            # Teacher panel
│   ├── runner/           # Safe code execution
│   ├── static/           # CSS, JS
│   └── templates/        # HTML templates
├── config.py
├── run.py
├── Procfile              # Railway start command
└── requirements.txt
```

---

## 🛡️ Безопасность выполнения кода

Сейчас используется `subprocess` с таймаутом и лимитом памяти. 
Для продакшна с большим количеством учеников рекомендуется добавить Docker sandbox.

---

## 📊 Модели данных

| Модель | Описание |
|--------|----------|
| `User` | Ученики и учителя |
| `Task` | Задачи (regular / speed) |
| `TestCase` | Тест-кейсы для задач |
| `Submission` | Сдачи кода учениками |
| `TypingText` | Тексты для тренажёра |
| `TypingSession` | Результаты сессий печати |
| `SpeedAttempt` | Попытки в спидране |
