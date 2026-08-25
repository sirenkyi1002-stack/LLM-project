import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY is not set. Add it to the .env file.")

client = OpenAI(api_key=api_key)

def chat():
    print("LLM Chatbot started (type 'exit' to quit)\n")
    
    # 1. Створюємо порожній список для збереження ВСІЄЇ історії діалогу
    history = []

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        if user_input.lower() == "exit":
            break

        # 2. Додаємо нове повідомлення користувача в історію
        history.append({"role": "user", "content": user_input})

        # 3. Передаємо в API весь список 'history' замість одного повідомлення
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history  # тепер тут зберігається весь контекст
        )

        answer = response.choices[0].message.content
        print("Bot:", answer, "\n")

        # 4. Обов'язково додаємо відповідь бота в історію, щоб він пам'ятав, що сказав
        history.append({"role": "assistant", "content": answer})

