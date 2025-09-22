import openai
import os
from .base_agent import BaseAgent

class DeveloperAgent(BaseAgent):
    def execute_task(self, task: str):
        if "структуру сайта" in task.lower():
            return {
                "files": ["index.html", "style.css"],
                "description": "Структура сайта с одним HTML и стилями"
            }
        if "html шаблон" in task.lower():
            prompt = f"Напиши базовый HTML шаблон для сайта: {task}"
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-4o",
                    messages=[{"role": "system", "content": prompt}],
                    api_key=os.environ.get("OPENAI_API_KEY"),
                )
                html_content = response["choices"][0]["message"]["content"]
                return {"index.html": html_content}
            except Exception as e:
                return {"index.html": f"<html><body><h1>Ошибка генерации: {e}</h1></body></html>"}

        if "тексты для сайта" in task.lower():
            prompt = f"Сгенерируй тексты для сайта на тему: {task}"
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-4o",
                    messages=[{"role": "system", "content": prompt}],
                    api_key=os.environ.get("OPENAI_API_KEY"),
                )
                texts = response["choices"][0]["message"]["content"]
                return {"texts": texts}
            except Exception as e:
                return {"texts": f"Ошибка генерации текстов: {e}"}
        return {"result": "Задача не распознана"}