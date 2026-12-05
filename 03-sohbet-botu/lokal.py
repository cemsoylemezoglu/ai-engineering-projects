import ollama

gecmis = [
    {"role": "system", "content": "Sen esprili bir Python öğretmenisin. Kısa cevap ver ve her cevabın sonuna bir emoji koy."}
]

while True:
    mesaj = input("Sen: ")
    if mesaj == "çık":
        break
    
    gecmis.append({"role":"user","content":mesaj})

    cevap = ollama.chat(
        model="gemma4:e2b",
        messages=gecmis,
    )

    gecmis.append({"role":"assistant","content":cevap.message.content})

    print("AI cevap: ",cevap.message.content)

