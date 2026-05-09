from agent.chat import chat
from memory.model import create_tables
# from rag.ingest import ingest_pdf

# # ✅ only ingest if empty
# if collection.count() == 0:
#     print("📥 Ingesting resume...")
#     ingest_pdf("data/resume.pdf")
# else:
#     print("✅ Resume already ingested")

create_tables()  # important
while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chat(user_input)
    print("Bot:", response)
