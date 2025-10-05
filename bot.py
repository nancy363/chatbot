import pyautogui
import pyperclip
import time
from openai import OpenAI

client = OpenAI(
    api_key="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",

    base_url="https://openrouter.ai/api/v1"
    )
def is_last_message_from_sender(chat_log, sender_name="Sunny"):
    # Split the chat log into individual messages
    messages = chat_log.strip().split("/2025")[-1]

    if sender_name in messages:
      return True
    return False

# Step 1: Click on the icon
pyautogui.click(463, 754)
time.sleep(1.0)
while True:
  # Wait for app/window to open

# Step 2: Drag from start to end position to select text
  pyautogui.moveTo(504, 99)
  pyautogui.mouseDown()
  pyautogui.moveTo(919,660, duration=1.0)  # Smooth drag
  pyautogui.mouseUp()
  time.sleep(1.0)

# Step 3: Copy selected text to clipboard
  pyautogui.hotkey('ctrl', 'c')
  pyautogui.click(504, 99)
  time.sleep(1.0)

# Step 4: Get clipboard contents
  chat_history = pyperclip.paste()

# Print or use the variable

  print(chat_history)
  if is_last_message_from_sender(chat_history): 


    completion = client.chat.completions.create(
    model="deepseek/deepseek-chat-v3-0324:free",
    messages=[
        {"role": "system", "content": "You are a person named Nancy who speaks hindi as well as english.You are from India and you are beautiful girl by heart. You analyse chat history and respond like Nancy. Output should be the next chat response as (text message only)"},
        {"role": "user", "content": chat_history}

    ]
    )
    response = completion.choices[0].message.content
    pyperclip.copy(response)
    # Step 5: Click at (765, 681)
    pyautogui.click(866, 689)
    time.sleep(1.0)

    # Step 6: Paste the text
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.0)

    # Step 7: Press Enter
    pyautogui.press('enter')


