from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def ask_questions(code):
    client = Groq()
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{
            "role": "user",
            "content": f"You are interviewing a fresher. Ask 3 easy questions about this code. Use simple English, one line each. Ask only about what is in the code. Do not give answers.\n\n{code}",
        }],
    )
    return response.choices[0].message.content


def check_answer(code, questions, answer):
    client = Groq()
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{
            "role": "user",
            "content": f"Code:\n{code}\n\nQuestions:\n{questions}\n\nStudent answer:\n{answer}\n\nIn simple English, say what is correct, what is missing, and give a better answer. Keep it short.",
        }],
    )
    return response.choices[0].message.content