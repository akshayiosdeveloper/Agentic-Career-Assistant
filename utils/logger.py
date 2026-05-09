def log_agent(message):
    print(f"🧠 [AGENT] {message}")


def log_tool(name):
    print(f"🔧 [TOOL] {name} called")


def log_input(data):
    print(f"📥 [INPUT] {data}")


def log_output(data):
    print(f"📤 [OUTPUT] {data}")


def log_error(err):
    print(f"❌ [ERROR] {err}")
