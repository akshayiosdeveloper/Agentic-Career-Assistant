import gradio as gr
from agent.chat import chat
from memory.model import create_tables
from rag.ingest import ingest_pdf

create_tables()  # important
# 🔹 Upload handler


def handle_upload(file):
    if file is None:
        return "❌ Please upload a file"

    print("📥 Uploading resume:", file.name)

    ingest_pdf(file.name)

    return "✅ Resume ingested successfully"


# 🔹 Chat handler
def handle_chat(message):
    print("🧠 handle_chat called with:", message)

    if not message:
        return "Please enter a message"

    response = chat(message)

    print("🤖 response from chat():", response)

    return response


# 🔹 Chat UI wrapper
def respond(message, chat_history):
    print("📩 respond() triggered")

    bot_response = handle_chat(message)

    chat_history = chat_history or []

    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": bot_response})

    return "", chat_history


# 🎨 UI Layout
with gr.Blocks() as demo:
    gr.Markdown("# 🤖 Agentic Career Assistant")

    # 🔥 Upload section
    with gr.Row():
        file_input = gr.File(label="Upload Resume (PDF)")
        upload_btn = gr.Button("Upload")

    upload_status = gr.Textbox(label="Upload Status")

    upload_btn.click(
        fn=handle_upload,
        inputs=file_input,
        outputs=upload_status
    )

    # 🔥 Chat section
    chatbot = gr.Chatbot()
    msg = gr.Textbox(label="Ask something")
    send_btn = gr.Button("Send")

    send_btn.click(
        fn=respond,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot]
    )

    # 🔥 Enter key support
    msg.submit(
        fn=respond,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot]
    )


demo.launch()
