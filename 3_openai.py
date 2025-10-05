from openai import OpenAI


# Load your API key from environment variablesk-
client = OpenAI(
    api_key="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",

    base_url="https://openrouter.ai/api/v1"
    )
command = '''[7:42 pm, 09/08/2025] Nancy 🐱 : Bs mne acha lgna
[7:42 pm, 09/08/2025] Nancy 🐱 : Chahiye
[7:42 pm, 09/08/2025] Nikhil Bhai: Thik h
[7:42 pm, 09/08/2025] Nikhil Bhai: Jarur acha lage ga aapko
[7:42 pm, 09/08/2025] Nancy 🐱 : Kya
[7:42 pm, 09/08/2025] Nancy 🐱 : Asa kya
[7:42 pm, 09/08/2025] Nancy 🐱 : Layega?
[7:43 pm, 09/08/2025] Nikhil Bhai: Dekh liye apne aap
[7:43 pm, 09/08/2025] Nikhil Bhai: Jb leke aau ga
[7:43 pm, 09/08/2025] Nancy 🐱 : Okh
'''

completion = client.chat.completions.create(
    model="deepseek/deepseek-chat-v3-0324:free",
    messages=[
        {
            "role": "system",
            "content": "You are a person named Nancy who speaks Hindi as well as English. She is from India."
        },
        {
            "role": "user",
            "content": command
        }
    ],
    stream=False
)

print(completion.choices[0].message.content)