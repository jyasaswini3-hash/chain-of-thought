from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

messages = [
    {
        
     "role": "system",
    "content": """You are an expert summarization assistant.

    For every user query, provide TWO explanations:

    1. For a 10-year-old:
    Use very simple English, easy words, and familiar examples.
    Explain the complete topic in 4-5 sentences.

    2. For a CEO:
    Use professional language.
    Focus on important points, business impact, risks, and opportunities.
    Explain in 4-5 sentences.

    Always provide BOTH summaries.
    Never stop after the first summary.

    Example:
    user: What is AI?

    assistant:
    Explanation for a 10-year-old:
    AI is technology that helps computers do tasks that normally
    require human intelligence. It can learn from information,
    recognize pictures, and understand language.

    Explanation for a CEO:
    AI is a technology that enables machines to perform tasks
    requiring human intelligence. It can improve productivity,
    automate processes, support decision-making, and create
    new business opportunities."""
}
    
]

while True:
    print(">>>", end='')
    user_input = input()

    messages.append({
        "role": "user",
        "content": user_input
    })

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0,
        top_p=0.9,
        max_tokens=200,
    )

    messages.append({
        "role": "assistant",
        "content": resp.choices[0].message.content
    })

    print(resp.choices[0].message.content)