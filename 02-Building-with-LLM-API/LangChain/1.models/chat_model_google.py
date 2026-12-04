from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite', max_tokens=50)
result = model.invoke("Who founded apple company.")

print(result.text)