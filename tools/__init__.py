import json
from datetime import date

import chainlit as cl
from dotenv import load_dotenv
from openai import AsyncOpenAI
from tools import CourseInfoTool, ScheduleTool, BookingTool

load_dotenv()
client = AsyncOpenAI()
course_tool = CourseInfoTool()
schedule_tool = ScheduleTool()

course = {"type": "string", "enum": list(course_tool.courses)}
day = {"type": "string", "description": "Data in formato YYYY-MM-DD"}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_course_info",
            "description": "Descrizione, ore e prezzo di un corso o di tutto il catalogo.",
            "parameters": {"type": "object", "properties": {"course_name": course}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_upcoming_classes",
            "description": "Date e posti liberi, filtrabili per corso e data minima inclusa.",
            "parameters": {
                "type": "object",
                "properties": {"course_name": course, "start_date": day},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "book_consultation",
            "description": "Senza parametri mostra gli orari. Con data e ora prenota un colloquio.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": day,
                    "time": {"type": "string", "description": "Ora in formato HH:MM"},
                },
            },
        },
    },
]


def handle_tool_call(tool_call):
    args = json.loads(tool_call.function.arguments)
    name = tool_call.function.name
    if name == "get_course_info":
        return course_tool.get_info(**args)
    if name == "get_upcoming_classes":
        return schedule_tool.get_classes(**args)
    if name == "book_consultation":
        return cl.user_session.get("booking").book_consultation(**args)
    return "Funzione sconosciuta."


async def llm(messages):
    return await client.chat.completions.create(
        model="gpt-4o-mini", messages=messages, tools=TOOLS, tool_choice="auto"
    )


@cl.on_chat_start
async def on_chat_start():
    cl.user_session.set("booking", BookingTool())
    cl.user_session.set("messages", [{
        "role": "developer",
        "content": (
            f"Sei l'assistente di una scuola di guida sportiva. Oggi è il {date.today()}. "
            "Rispondi in italiano usando le funzioni per tutti i dati della scuola. "
            "Puoi prenotare solo colloqui simulati, su richiesta esplicita con data e ora. "
            "Per consultare gli orari chiama book_consultation senza argomenti. "
            "Se manca un dato chiedilo. Specifica che le prenotazioni sono simulate."
        ),
    }])


@cl.on_message
async def main(message: cl.Message):
    messages = cl.user_session.get("messages")
    messages.append({"role": "user", "content": message.content})

    for _ in range(6):
        completion = await llm(messages)
        response = completion.choices[0].message
        messages.append(response)
        if not response.tool_calls:
            answer = response.content or response.refusal or "Riprova con una domanda più precisa."
            break

        # Restituiamo al modello il risultato di ogni funzione richiesta.
        for call in response.tool_calls:
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": handle_tool_call(call),
            })
    else:
        answer = "Non riesco a completare la richiesta. Prova con una domanda alla volta."

    cl.user_session.set("messages", messages)
    await cl.Message(content=answer).send()
