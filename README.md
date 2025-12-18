# VPD06 AI API - Универсальный чат-бот с поддержкой думающих моделей

Универсальный чат-бот с поддержкой двух режимов работы:
- **Думающая модель** (Claude Sonnet 4.5 от Anthropic) - показывает процесс размышления
- **Обычная модель** (OpenAI) - стандартный режим работы

## 🚀 Возможности

- ✅ Поддержка двух режимов работы: думающая и обычная модель
- ✅ Отображение процесса размышления для думающей модели
- ✅ Сохранение контекста диалога
- ✅ Настраиваемый системный промпт
- ✅ Гибкие параметры генерации (temperature, max_tokens)
- ✅ Работа через прокси API (proxyapi.ru)

## 📋 Требования

- Python 3.8+
- API ключи:
  - `ANTHROPIC_API_KEY` - для думающей модели (Claude)
  - `OPENAI_API_KEY` - для обычной модели

## 🔧 Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Alexgrig77/VPD06_AI_API.git
cd VPD06_AI_API
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
```

3. Активируйте окружение:
```bash
# Windows (PowerShell)
.\venv\Scripts\activate

# Windows (CMD)
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

## ⚙️ Настройка

### Создание файла .env

Создайте файл `.env` в корне проекта:

```env
# Для думающей модели (Claude от Anthropic)
ANTHROPIC_API_KEY=ваш_anthropic_api_ключ

# Для обычной модели (OpenAI)
OPENAI_API_KEY=ваш_openai_api_ключ
```

**Примечание:** Для работы достаточно одного ключа в зависимости от выбранного режима.

## 🎮 Использование

### Запуск программы

```bash
python chat_bot.py
```

При запуске программа предложит выбрать режим работы:
1. **Думающая модель (Claude от Anthropic)** - по умолчанию
2. **Обычная модель (OpenAI)**

### Пример работы с думающей моделью

```
Выберите режим работы:
1. Думающая модель (Claude от Anthropic) - по умолчанию
2. Обычная модель (OpenAI)

Введите номер режима (1 или 2, Enter для режима по умолчанию): 

Выбран режим: Думающая модель (Claude от Anthropic)

Чат-бот готов! Введите 'exit' для выхода.

Вы: Привет!

💭 Размышление:
The user has greeted me in Russian, saying "Привет!" which means "Hello!" or "Hi!"

I should respond in a friendly way in Russian.

💬 Ответ:
Привет! Как дела? Чем могу помочь?
```

## 📚 API

### Использование в коде

```python
from chat_bot import ChatBot

# Создание бота с думающей моделью (по умолчанию)
bot = ChatBot(use_thinking_model=True)

# Или с обычной моделью
bot = ChatBot(use_thinking_model=False, model="o4-mini")

# Установка системного промпта
bot.set_system_prompt("Вы - полезный AI-ассистент. Отвечайте на русском языке.")

# Генерация ответа
response = bot.generate_response("Привет!")

# Очистка истории
bot.clear_history()

# Получение истории
history = bot.get_history()
```

### Параметры класса ChatBot

```python
ChatBot(
    use_thinking_model: bool = True,  # Использовать думающую модель
    api_key: Optional[str] = None,    # API ключ (опционально, можно через .env)
    model: str = "o4-mini"            # Модель для OpenAI (если use_thinking_model=False)
)
```

### Методы класса

- `add_message(role: str, content: str)` - Добавить сообщение в историю
- `generate_response(user_message: str, temperature: float = 0.7, max_tokens: Optional[int] = None)` - Генерировать ответ
- `clear_history()` - Очистить историю сообщений
- `get_history()` - Получить историю сообщений
- `set_system_prompt(prompt: str)` - Установить системный промпт

## 📁 Структура проекта

```
VPD06_AI_API/
├── chat_bot.py          # Основной файл с классом ChatBot
├── test_agent.py        # Тестовый файл для проверки думающей модели
├── requirements.txt     # Зависимости проекта
├── README.md            # Документация
└── .env                 # Файл с API ключами (создается вручную)
```

## 🔍 Особенности думающей модели

При использовании думающей модели (Claude Sonnet 4.5):
- Показывается процесс размышления перед финальным ответом
- Используется `budget_tokens=1500` для thinking процесса
- `max_tokens` автоматически устанавливается в 2048 (больше budget_tokens)
- Ответ форматируется с разделением на "Размышление" и "Ответ"

## 🛠️ Технические детали

### Думающая модель (Claude)
- Модель: `claude-sonnet-4-5`
- Прокси: `https://api.proxyapi.ru/anthropic`
- Thinking budget: 1500 токенов
- Max tokens: 2048 (по умолчанию)

### Обычная модель (OpenAI)
- Модель: настраиваемая (по умолчанию `o4-mini`)
- Прокси: `https://api.proxyapi.ru/openai/v1`
- Max tokens: 1000 (по умолчанию)

## 📝 Лицензия

Этот проект находится в открытом доступе.

## 🤝 Вклад в проект

Приветствуются любые улучшения и предложения! Создавайте Issues и Pull Requests.

## 📞 Контакты

Репозиторий: [https://github.com/Alexgrig77/VPD06_AI_API](https://github.com/Alexgrig77/VPD06_AI_API)
