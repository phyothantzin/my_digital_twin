from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os
import json

load_dotenv(override=True)

MODEL_NAME = "openai/gpt-oss-20b"

openai = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"),
                base_url="https://api.groq.com/openai/v1")

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]

def judge_work_scope(response_text: str) -> bool:
    judge_prompt = """You are a scope guard for a digital twin work assistant.
    Evaluate whether the assistant's response is appropriate.

    Mark as IN SCOPE (true) if the response is:
    1. Related to work, career, professional projects, or work contact/scheduling.
    2. A polite greeting, introduction, or offer to help (e.g., "Hi", "Hello", "How can I help you today?").

    Mark as OUT OF SCOPE (false) if the response answers off-topic personal, entertainment, or non-work questions (e.g., recipes, movies, trivia).

    Respond with only JSON in this exact format:
    {"in_scope": true} or {"in_scope": false}"""

    completion = openai.chat.completions.create(
        model=MODEL_NAME,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": judge_prompt},
            {"role": "user", "content": response_text},
        ],
    )

    raw = completion.choices[0].message.content or "{}"
    try:
        parsed = json.loads(raw)
        val = parsed.get("in_scope", False)
        if isinstance(val, bool):
            return val
        return str(val).strip().lower() == "true"
    except json.JSONDecodeError:
        return raw.strip().lower() == "true"

def chat(message, history):
    formatted_history = [
        {"role": h["role"], "content": h["content"]} for h in history
    ]

    messages = (
        [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]
        + formatted_history
        + [{"role": "user", "content": message}]
    )

    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    draft_reply = response.choices[0].message.content

    if judge_work_scope(draft_reply):
        return draft_reply

    messages.append({"role": "assistant", "content": draft_reply})
    messages.append({
        "role": "user",
        "content": (
            "Your previous response went outside work-related topics. "
            "Politely decline to answer off-topic questions and ask how you can help with work-related topics instead."
        ),
    })

    fallback = openai.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
    )
    return fallback.choices[0].message.content or (
        "I can only help with work-related questions. Please ask something related to my work."
    )


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        title="Digital Twin",
        description="Talk to my AI twin about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
