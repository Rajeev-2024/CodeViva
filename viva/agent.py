import json
from dotenv import load_dotenv
from groq import Groq, BadRequestError
from .llm import check_answer

load_dotenv()

def follow_up(text):
    return "Next question:\n" + text

def hint(text):
    return "Hint:\n" + text

def explain(text):
    return "Explanation:\n" + text


def make_tool(name, description):
    return {"type": "function", "function": {
        "name": name,
        "description": description,
        "parameters": {"type": "object",
                        "properties": {"text": {"type": "array", "items": {"type": "string"}, "description": "Short points for the student, one point per item. Write the actual feedback."}},
                       "required": ["text"]},
    }}

tools = [
    make_tool("follow_up", "All answers are good. The points in text must end with one new, slightly harder question about the code."),
    make_tool("hint", "Answer is partly right. text is a small clue."),
    make_tool("explain", "Answer is wrong or unknown. text is a simple explanation."),
]

available = {"follow_up": follow_up, "hint": hint, "explain": explain}

def run_agent(code, questions, answer):
    client = Groq()
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": f"Code:\n{code}\n\nQuestions:\n{questions}\n\nStudent answer:\n{answer}\n\nCall one tool. Use very simple English. First, for each question the student answered, say what is right or wrong and show a better way to write the answer, one point per question. Then add the follow-up question, hint or explanation as the last point."}],
            tools=tools,
            tool_choice="required",
        )
    except BadRequestError:
        return check_answer(code, questions, answer)

    call = response.choices[0].message.tool_calls[0]
    data = json.loads(call.function.arguments)
    points = "\n\n".join(data["text"])
    return available[call.function.name](points)