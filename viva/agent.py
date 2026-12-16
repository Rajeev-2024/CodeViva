import json
from dotenv import load_dotenv
from groq import Groq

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
                       "properties": {"text": {"type": "string"}},
                       "required": ["text"]},
    }}

tools = [
    make_tool("follow_up", "Answer is good. text is one harder question."),
    make_tool("hint", "Answer is partly right. text is a small clue."),
    make_tool("explain", "Answer is wrong or unknown. text is a simple explanation."),
]

available = {"follow_up": follow_up, "hint": hint, "explain": explain}

def run_agent(code, questions, answer):
    client = Groq()
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": f"Code:\n{code}\n\nQuestions:\n{questions}\n\nStudent answer:\n{answer}\n\nPick one tool. Use simple English."}],
        tools=tools,
        tool_choice="required",
    )
    call = response.choices[0].message.tool_calls[0]
    data = json.loads(call.function.arguments)
    return available[call.function.name](data["text"])