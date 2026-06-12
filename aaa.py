import google.generativeai as genai

import os

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash"
)

response = model.generate_content("Viết một bài văn ngắn về chủ đề 'Tầm quan trọng của việc học tiếng Anh'")

print(response.text)