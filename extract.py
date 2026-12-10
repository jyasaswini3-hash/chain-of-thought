from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

messages = [
    {
        
     "role": "system",
    "content": """You are an information extraction assistant.
    Extract the person's name, email, phone number, date, and amount
    from the user's message.

    Return the result in valid JSON format.
    If any information is missing, return null.

    Example:
    user: Rahul ordered a laptop on 5 December 2026.
    His email is rahul@gmail.com and he paid Rs.45000.
    His phone number is 9876543210.

    assistant:
    {
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "date": "5 December 2026",
        "amount": "Rs.45000"
    }"""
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