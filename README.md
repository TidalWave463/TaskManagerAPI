# Менеджер управления задачами

Представляет собой серверное приложение менеджера управления задачами. 

Файловая структура
```
task-manager-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── users/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── service.py
│   │   └── router.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── service.py
│   │   ├── dependencies.py
│   │   └── router.py
│   └── tasks/
│       ├── __init__.py
│       ├── models.py
│       ├── schemas.py
│       ├── service.py
│       └── router.py
├── requirements.txt
├── README.md
├── .gitignore
└── taskbox.db 
```
Краткое описание папок

Users - хранит в себе файлы отвечающие за вход в систему, изменение информации о пользователе и т.д.
Auth - хранит файлы отвечающие за регистрацию, получение токена и выход из текущей сессии.
Tasks - Хранит файлы отвечающие за создание, изменение и удаление задач, созданных пользователями.

## Установка

```
После копирования репозитория нужно создать виртуальное окружение.
"python -m venv .venv"

После создания виртуального окружения нужно сделать одно из двух:
Перезапустить VS Code или прописать "source .venv/Scripts/activate"

Дальше нужно загрузить зависимости, без которых программа работать не будет.
"python -m pip install -r requirements.txt"

После этого нужно запустить сессию в uvicorn
"python -m uvicorn app.main:app --reload"

Приложение запущено и теперь можно перейти на "http://127.0.0.1:8000/docs" для использования менеджера задач.


```

## Usage

```
```

## Contributing

PRs accepted.

## License

MIT © Richard McRichface
