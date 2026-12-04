# Digital Twin AI Agent

An interactive, AI-powered **Digital Twin** designed to answer professional questions on my behalf. Built with Python, OpenAI, and Gradio, this agent acts as a 24/7 professional representative—handling inquiries about my work, career background, projects, and contact/scheduling requests while staying strictly within a professional scope.

**Live Demo:** [https://my-digital-twin-eqcy.onrender.com](https://my-digital-twin-eqcy.onrender.com)

---

## What It Can Do

* **Professional Q&A:** Answers questions regarding my professional experience, technical skills, projects, and career background.
* **Contact & Email Capture (Tool Calling):** Equipped with function/tool calling (`record_email_tool`) to securely record visitor email addresses when someone wants to get in touch or schedule a follow-up.
* **LLM-as-a-Judge Guardrail:** Uses a secondary LLM evaluation layer (`judge_work_scope`) to verify that every response stays strictly within work-related topics (while naturally allowing polite greetings and introductions). Off-topic questions are politely declined and redirected back to professional topics.
* **Interactive Chat UI:** Powered by Gradio's `ChatInterface` for a clean, responsive, and easy-to-use conversational experience.

---

## Where to Find It

* **Live Application:** [https://my-digital-twin-eqcy.onrender.com](https://my-digital-twin-eqcy.onrender.com)
* *(Note: As the app is hosted on Render's free tier, the initial load may take a few seconds if the instance is spinning up from sleep.)*

---

## Tech Stack

* **Language:** Python 3.12+
* **LLM & Tool Calling:** OpenAI API with GROQ provided model (`chat.completions` with JSON mode & tool calling)
* **Frontend / UI:** Gradio (`gr.ChatInterface`)
* **Hosting:** Render
