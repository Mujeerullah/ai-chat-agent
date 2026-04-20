# ui.py
import gradio as gr
import requests

API = "http://localhost:8000"
current_session_id = None


def chat(user_message, history):
    global current_session_id

    payload = {"message": user_message}
    if current_session_id:
        payload["session_id"] = current_session_id

    try:
        r = requests.post(f"{API}/chat", json=payload, timeout=60)
        data = r.json()
        current_session_id = data["session_id"]
        reply = f"{data['reply']}\n\n⏱ {data['response_time_ms']}ms · {data['tokens_used']} tokens"
    except Exception as e:
        reply = f"Error: {e}"

    history.append({"role": "user", "content": user_message})
    history.append({"role": "assistant", "content": reply})
    return "", history


def new_chat():
    global current_session_id
    current_session_id = None
    return []


with gr.Blocks(title="AI Support Agent") as demo:
    gr.Markdown("## 🤖 AI Chat Support Agent\nRunning 100% offline on your GPU")
    chatbot = gr.Chatbot(height=500)  # Removed the 'type' parameter
    with gr.Row():
        msg = gr.Textbox(placeholder="Type your message...", scale=9)
        send_btn = gr.Button("Send", scale=1, variant="primary")
    with gr.Row():
        clear_btn = gr.Button("New Chat")

    send_btn.click(chat, [msg, chatbot], [msg, chatbot])
    msg.submit(chat, [msg, chatbot], [msg, chatbot])
    clear_btn.click(new_chat, outputs=[chatbot])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)