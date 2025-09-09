import requests
import gradio as gr

API_KEY = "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"
BASE_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-oss-120b:free"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def free_chat(history, message):
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": message}]
    }
    response = requests.post(BASE_URL, headers=headers, json=payload)
    data = response.json()

    if "choices" in data:
        reply = data["choices"][0]["message"]["content"]
    elif "error" in data:
        reply = f"❌ Error: {data['error']['message']}"
    else:
        reply = "⚠️ Unexpected response format"

    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})

    return history, ""

with gr.Blocks() as demo:
    gr.Markdown("## 🤖 Free Chatbot (OpenRouter gpt-oss-120b:free)")

    chatbot = gr.Chatbot(elem_id="chatbot", height=400, type="messages")

    msg = gr.Textbox(placeholder="Type your message...")
    clear = gr.Button("Clear Chat")

    msg.submit(free_chat, [chatbot, msg], [chatbot, msg])
    clear.click(lambda: [], None, chatbot)  # Clears chat

demo.launch(share=True)


