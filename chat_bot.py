import os
from openai import OpenAI
import anthropic
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Загружаем переменные из .env файла
load_dotenv()


class ChatBot:
    def __init__(self, use_thinking_model: bool = True, api_key: Optional[str] = None, model: str = "o4-mini"):
        """
        Инициализация чат-бота

        Args:
            use_thinking_model: Использовать думающую модель (Claude от Anthropic) или обычную (OpenAI)
            api_key: API ключ. Если не указан, берется из переменной окружения
            model: Модель для использования
        """
        self.use_thinking_model = use_thinking_model
        
        if use_thinking_model:
            # Инициализация Anthropic клиента для думающей модели
            self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
            if not self.api_key:
                raise ValueError("API ключ Anthropic не найден. Укажите его в конструкторе или переменной окружения ANTHROPIC_API_KEY")
            
            self.client = anthropic.Anthropic(
                api_key=self.api_key,
                base_url="https://api.proxyapi.ru/anthropic",
            )
            self.model = "claude-sonnet-4-5"
        else:
            # Инициализация OpenAI клиента для обычной модели
            self.api_key = api_key or os.getenv("OPENAI_API_KEY")
            if not self.api_key:
                raise ValueError("API ключ OpenAI не найден. Укажите его в конструкторе или переменной окружения OPENAI_API_KEY")
            
            self.client = OpenAI(api_key=self.api_key, base_url="https://api.proxyapi.ru/openai/v1")
            self.model = model
        
        self.messages: List[Dict[str, str]] = []

    def add_message(self, role: str, content: str) -> None:
        """
        Добавляет сообщение в историю чата

        Args:
            role: Роль отправителя ('user' или 'assistant')
            content: Текст сообщения
        """
        self.messages.append({"role": role, "content": content})

    def generate_response(self, user_message: str, temperature: float = 0.7, max_tokens: Optional[int] = None) -> str:
        """
        Генерирует ответ на сообщение пользователя с учетом контекста

        Args:
            user_message: Сообщение пользователя
            temperature: Температура генерации (0.0 - 1.0)
            max_tokens: Максимальное количество токенов в ответе

        Returns:
            str: Ответ ассистента
        """
        # Добавляем сообщение пользователя в историю
        self.add_message("user", user_message)

        try:
            if self.use_thinking_model:
                # Используем думающую модель Claude от Anthropic
                # Для думающей модели max_tokens должен быть больше budget_tokens
                thinking_budget = 1500
                # Гарантируем, что max_tokens всегда больше budget_tokens
                if max_tokens is None or max_tokens <= thinking_budget:
                    max_tokens = 2048  # Значение по умолчанию из test_agent.py (больше budget_tokens)
                
                # Преобразуем формат сообщений для Anthropic API
                anthropic_messages = []
                for msg in self.messages:
                    if msg["role"] == "system":
                        # Системные сообщения обрабатываются отдельно
                        continue
                    anthropic_messages.append({
                        "role": msg["role"],
                        "content": [{"type": "text", "text": msg["content"]}]
                    })
                
                # Получаем системный промпт, если есть
                system_prompt = None
                for msg in self.messages:
                    if msg["role"] == "system":
                        system_prompt = msg["content"]
                        break
                
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=max_tokens,
                    thinking={
                        "type": "enabled",
                        "budget_tokens": thinking_budget
                    },
                    messages=anthropic_messages,
                    system=system_prompt if system_prompt else None
                )
                
                # Получаем ответ ассистента с процессом размышления
                thinking_text = ""
                final_text = ""
                
                for block in response.content:
                    block_type = getattr(block, 'type', None)
                    block_class = type(block).__name__
                    
                    # Извлекаем thinking из ThinkingBlock
                    if 'Thinking' in block_class or block_type == 'thinking':
                        thinking_content = getattr(block, 'thinking', None)
                        if thinking_content:
                            thinking_text = thinking_content
                    
                    # Извлекаем финальный текст из TextBlock
                    elif block_type == 'text':
                        text_content = getattr(block, 'text', None)
                        if text_content:
                            final_text += text_content
                    # Если есть атрибут text, пробуем извлечь
                    elif hasattr(block, 'text'):
                        try:
                            text_content = block.text
                            if text_content:
                                final_text += text_content
                        except (AttributeError, TypeError):
                            pass
                
                # Формируем ответ с процессом размышления
                if thinking_text:
                    assistant_response = f"💭 Размышление:\n{thinking_text}\n\n💬 Ответ:\n{final_text if final_text else 'Нет текстового ответа.'}"
                else:
                    assistant_response = final_text if final_text else "Не удалось извлечь ответ из ответа модели."
            else:
                # Используем обычную модель OpenAI
                if max_tokens is None:
                    max_tokens = 1000  # Значение по умолчанию для OpenAI
                
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=self.messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                
                # Получаем ответ ассистента
                assistant_response = response.choices[0].message.content

            # Добавляем ответ в историю
            self.add_message("assistant", assistant_response)

            return assistant_response

        except Exception as e:
            error_msg = f"Ошибка при генерации ответа: {str(e)}"
            print(error_msg)
            return error_msg

    def clear_history(self) -> None:
        """Очищает историю сообщений"""
        self.messages = []

    def get_history(self) -> List[Dict[str, str]]:
        """Возвращает историю сообщений"""
        return self.messages.copy()

    def set_system_prompt(self, prompt: str) -> None:
        """
        Устанавливает системный промпт для бота

        Args:
            prompt: Системный промпт
        """
        # Очищаем историю и устанавливаем системный промпт
        self.messages = [{"role": "system", "content": prompt}]


def main():
    """Пример использования чат-бота"""
    # Выбор режима работы
    print("Выберите режим работы:")
    print("1. Думающая модель (Claude от Anthropic) - по умолчанию")
    print("2. Обычная модель (OpenAI)")
    
    choice = input("\nВведите номер режима (1 или 2, Enter для режима по умолчанию): ").strip()
    
    if choice == "2":
        use_thinking = False
        print("\nВыбран режим: Обычная модель (OpenAI)")
    else:
        use_thinking = True
        print("\nВыбран режим: Думающая модель (Claude от Anthropic)")
    
    # Создаем экземпляр бота
    bot = ChatBot(use_thinking_model=use_thinking)

    # Устанавливаем системный промпт
    bot.set_system_prompt("Вы - полезный AI-ассистент. Отвечайте на русском языке.")

    print("\nЧат-бот готов! Введите 'exit' для выхода.")

    try:
        while True:
            user_input = input("\nВы: ")
            if user_input.lower() == 'exit':
                break

            response = bot.generate_response(user_input)
            print(f"\nБот: {response}")
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    finally:
        print("\nИстория чата:")
        for msg in bot.get_history():
            print(f"{msg['role'].capitalize()}: {msg['content']}")


if __name__ == "__main__":
    main()
