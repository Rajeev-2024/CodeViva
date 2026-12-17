from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def ask_ai(prompt):
    client = Groq()
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content

def ask_questions(code, old_questions=""):
    return ask_ai(f"""You are interviewing a fresher. Use very simple English.

Code:
{code}

Old questions, already asked. Do NOT answer them and do not ask them again:
{old_questions}

Write exactly 3 new easy questions about the code, numbered 1 to 3.
Do NOT write any answers, headings or extra text.
Only if the code has a real error, first write one line starting with "Error:" that says which line is wrong, with a small clue. If there is no error, do not mention errors.
Plain text only, no symbols like ** or ###.""")

def check_answer(code, questions, answer):
    return ask_ai(f"""You are a friendly teacher. Use very simple English and speak to the student as "you".

Code:
{code}

Questions:
{questions}

Student answer:
{answer}

Review every question. Each review MUST have all 3 lines below, even when the answer is correct:

Question <number>: <Correct, Partly correct or Wrong>
You are missing: <a full sentence explaining what is wrong or missing, and why. If nothing, write Nothing>
You should say like this: <a complete sentence that fully answers the question>

Leave a blank line between questions. Plain text only.""")