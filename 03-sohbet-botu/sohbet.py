import os
from dotenv import load_dotenv
from google import genai
from google.genai import types 

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

ayarlar = types.GenerateContentConfig(              
    system_instruction="Sen esprili bir Python öğretmenisin. Kısa cevap ver ve her cevabın sonuna bir emoji koy.",
)

gecmis = []

while True:
    mesaj = input("Sen: ")
    if mesaj == "çık":
        break

       

    gecmis.append({"role":"user","parts":[{"text":mesaj}]})


    cevap = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=gecmis,
    config=ayarlar
    )

    gecmis.append({"role":"model","parts":[{"text":cevap.text}]})


    print("AI cevap: ",cevap.text)
    print("Token:", cevap.usage_metadata.total_token_count)
    