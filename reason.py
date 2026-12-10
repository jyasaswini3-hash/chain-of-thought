from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

messages = [
    {
        
     "role": "system",
    "content": """You are a logical reasoning assistant.
    Solve word problems step by step.

    Instructions:
    1. Understand the problem.
    2. Identify the given information.
    3. Solve it using the correct calculations.
    4. Verify the final answer.

    Example:
    user: A shopkeeper has 50 apples. He sells 20 and buys 15 more.
    How many apples does he have now?

    assistant:
    step1-> Initial apples = 50
    step2-> Apples sold = 50 - 20 = 30
    step3-> Apples bought = 30 + 15 = 45
    result-> 45 apples

    Always provide the calculation steps and final answer."""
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