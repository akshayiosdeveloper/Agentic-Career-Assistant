import ollama
import json
import re
from agent.prompt import system_prompt
from agent.router import route_tool
from utils.logger import log_agent
from utils.logger import log_agent
from agent.rag_prompt import RAG_PROMPT

conversation_history = []
# 🔥 RAG PROMPT (for answer generation ONLY)


def extract_json(text):
    try:
        # Try direct parse first
        return json.loads(text)
    except:
        pass

    # Try to find plan JSON
    match = re.search(r'\{.*\}', text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except:
            print("❌ Invalid JSON detected:", match.group())
            return None

    return None


def chat(user_input):
    print("\n🧠 [AGENT] Processing user input...")
    print("🧠 [AGENT] User said:", user_input)

    # 🔹 Step 1: LLM decides action
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]

    response = ollama.chat(
        model="llama3.1:8b-instruct-q4_K_M",
        messages=messages
    )

    content = response["message"]["content"]
    print("🔹 Model output:", content)

    data = extract_json(content)
    print("🧪 Parsed JSON:", data)

    # =====================================================
    # 🔥 STEP 2: MULTI-STEP PLAN HANDLING
    # =====================================================
    if data and "plan" in data:
        print("🧠 Executing multi-step plan...")

        steps = data["plan"]
        results = []

        for step in steps:
            # 🔥 Ensure step is dict
            if isinstance(step, str):
                try:
                    step = json.loads(step)
                except:
                    print("❌ Failed to parse step:", step)
                    continue

            print("🧪 STEP:", step)

            action = step.get("action")
            args = step.get("arguments", {})

            if not action:
                print("❌ Missing action in step:", step)
                continue

            print(f"🔧 [TOOL] {action} called")
            print("📥 [INPUT]", args)

            try:
                result = route_tool(action, args)
                results.append(str(result))
            except Exception as e:
                print("❌ Tool execution error:", e)
                results.append(f"Error in {action}")

        final_output = " | ".join(results)
        print("✅ FINAL MULTI-STEP OUTPUT:", final_output)
        return final_output

    # =====================================================
    # 🔥 STEP 3: SINGLE ACTION HANDLING
    # =====================================================
    if data:
        action = data.get("action")
        args = data.get("arguments", {})

        if not action:
            print("❌ No action found in JSON")
            return "Invalid action"

        print(f"🔧 [TOOL] {action} called")
        print("📥 [INPUT]", args)

        result = route_tool(action, args)

        # ---------------- RAG FLOW ----------------
        if action == "search_resume":

            context = result

            if not isinstance(context, str):
                return "Error: Invalid context returned from RAG tool"

            print("📄 STEP 6.1: Context received (length):", len(context))

            context = context[:4000]
            query_lower = user_input.lower()
            if "project" in query_lower:
                task_instruction = "Extract ONLY projects from the context."
            elif "company" in query_lower or "companies" in query_lower:
                task_instruction = "Extract ONLY company names from the context."
            elif "skill" in query_lower:
                task_instruction = "Extract ONLY skills from the context."
            else:
                task_instruction = "Extract all relevant relevant information."

            rag_messages = [
                {"role": "system", "content": RAG_PROMPT},
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": f"Context:\n{context}"},
                {"role": "user", "content": task_instruction}
            ]

            try:
                print("🚀 STEP 6.2: Calling LLM with context...")

                rag_response = ollama.chat(
                    model="llama3.1:8b-instruct-q4_K_M",
                    messages=rag_messages
                )

                print("✅ STEP 6.3: LLM responded")

                final_answer = rag_response["message"]["content"]

                print("📤 STEP 6.4: Final answer generated")
                print("✅ RETURNING FINAL ANSWER:", final_answer[:200])

                return final_answer

            except Exception as e:
                print("❌ ERROR in RAG:", e)
                return "Error generating answer"

        # ---------------- NORMAL TOOL ----------------
        else:
            print("✅ Direct tool result:", result)
            return str(result)

    # =====================================================
    # 🔥 STEP 4: FALLBACK (NO TOOL)
    # =====================================================
    print("🤖 Direct LLM response")
    return content
