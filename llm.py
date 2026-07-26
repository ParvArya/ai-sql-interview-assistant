from groq import Groq

from config import GROQ_API_KEY, MODEL_NAME
from prompts.system_prompts import SYSTEM_PROMPT
from prompts.interview_prompts import INTERVIEW_SYSTEM_PROMPT

client = Groq(api_key=GROQ_API_KEY)


# ==========================================================
# HELPER
# ==========================================================

def _generate(messages):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.4,
        max_tokens=1800
    )

    print("=" * 80)
    print(response)
    print("=" * 80)

    content = response.choices[0].message.content
    print("CONTENT:", repr(content))

    return content
# ==========================================================
# LEARN SQL MODE
# ==========================================================

def generate_response(prompt):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    return _generate(messages)


def ask_llm(user_question):

    prompt = f"""
User Question

{user_question}

Answer professionally.

If SQL is required,
show examples.

Keep formatting clean.
"""

    return generate_response(prompt)


# ==========================================================
# INTERVIEW MODE
# ==========================================================

def create_interview(company, difficulty, questions):

    system_prompt = f"""
{INTERVIEW_SYSTEM_PROMPT}

Company: {company}

Difficulty: {difficulty}

Total Questions: {questions}

You are conducting a professional SQL interview.

Rules:

• Stay in interviewer mode.

• Ask ONLY ONE question.

• Wait for the answer.

• Never reveal future questions.

• Never evaluate until the candidate answers.

• Every question must contain

# Question X

## Business Scenario

## Table Schema

Use a markdown table.

## Task

## Requirements

## Sorting Requirement

Finish with

Please provide your SQL query below.
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    first_question = _generate(messages)

    messages.append(
        {
            "role": "assistant",
            "content": first_question
        }
    )

    chat = {
        "messages": messages
    }

    return chat, first_question

# ==========================================================
# EVALUATE ANSWER
# ==========================================================

def evaluate_answer(chat, user_answer):

    evaluation_prompt = f"""
Candidate Answer

{user_answer}

You are evaluating ONLY the candidate's SQL solution.

Do NOT ask another question.

Return your response in EXACTLY the following format.

# Evaluation

## Score

X/10

## Strengths

- Bullet points

## Mistakes

- Bullet points

## Suggestions for Improvement

- Bullet points

## Ideal SQL Solution

```sql
SELECT ...
"""

    chat["messages"].append(
    {
        "role": "user",
        "content": evaluation_prompt
    }
    )

    reply = _generate(chat["messages"])

    chat["messages"].append(
    {
        "role": "assistant",
        "content": reply
    }
    )

    return reply

# ==========================================================
# NEXT QUESTION
# ==========================================================

def generate_next_question(chat):

    prompt = """
Generate ONLY the NEXT SQL interview question.

You are conducting a FAANG SQL interview.

STRICT RULES

1. NEVER ask more than ONE question.

2. NEVER provide the solution.

3. NEVER provide hints.

4. NEVER evaluate anything.

5. WAIT for the candidate's response.

6. EVERY QUESTION MUST FOLLOW THIS FORMAT EXACTLY.

-------------------------------------------------------

# Question X: <Title>

## Business Scenario

Write a realistic Amazon business scenario.

Examples:

- Amazon Retail
- Amazon Logistics
- Amazon Warehouse
- Amazon Prime
- Amazon Alexa
- Amazon Payments
- Amazon Advertising

-------------------------------------------------------

## Table Schema

You MUST display the schema as a MARKDOWN TABLE.

Example:

| Column Name | Data Type | Description |
|------------|-----------|-------------|
| order_id | INT | Unique order ID |
| customer_id | INT | Customer ID |
| order_date | DATE | Date of order |
| total_amount | DECIMAL | Order value |

DO NOT write:

"You have an orders table with columns..."

Always use the markdown table above.

-------------------------------------------------------

## Task

Explain exactly what SQL query is required.

-------------------------------------------------------

## Requirements

List every requirement as bullet points.

Example:

- Include customers with no orders.
- Return total revenue.
- Replace NULL with 0.
- Sort by revenue DESC.

-------------------------------------------------------

End ONLY with:

Please provide your SQL query below.

Nothing else.
"""

    chat["messages"].append(
        {
            "role": "user",
            "content": prompt
        }
    )

    question = _generate(chat["messages"])

    chat["messages"].append(
        {
            "role": "assistant",
            "content": question
        }
    )

    return question
# ==========================================================
# RESET CHAT
# ==========================================================

def reset_interview(chat):
    """
    Clears the interview history while keeping the object valid.
    """

    chat["messages"] = []


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("Testing Learn SQL Mode")
    print("=" * 60)

    response = ask_llm("What is SQL?")

    print(response)