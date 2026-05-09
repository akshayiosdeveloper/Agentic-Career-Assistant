from tools.math_tools import add_numbers
from tools.qa_tools import save_question
from tools.user_tools import save_user_data
from tools.rag_tools import search_resume_tool
from tools.user_tools import get_user_data
from utils.logger import log_tool, log_input, log_output, log_error

TOOLS = {
    "add_numbers": add_numbers,
    "save_user_data": save_user_data,
    "save_question": save_question,
    "search_resume": search_resume_tool,
    "get_user_data": get_user_data,
}


def route_tool(action, args):
    try:
        log_tool(action)
        log_input(args)

        result = TOOLS[action](**args)

        # log_output(result)
        return result

    except Exception as e:
        log_error(e)
        return f"⚠️ Tool error: {e}"
