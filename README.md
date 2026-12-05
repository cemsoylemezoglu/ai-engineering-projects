# AI Engineering Projects

AI engineer olma yolunda yaptığım projeler. Her proje kendi numaralı klasöründe yer alıyor.

## Projeler

- **01 Görev Uygulaması** (`01-gorev-uygulamasi`) — Python ile yazılmış, terminalde çalışan ve görevleri bir JSON dosyasına kaydeden basit bir görev uygulaması.
- **02 Hava Durumu** (`02-hava-durumu`) — Kullanıcının yazdığı şehrin anlık hava durumunu gösterir; şehir adını koordinata çevirmek ve hava verisini almak için iki API'yi arka arkaya kullanır. *(Python, requests, REST API, JSON)*
- **03 Sohbet Botu** (`03-sohbet-botu`) — Terminalde çalışan, konuşmayı hatırlayan AI sohbet botu. İki sürümü var: `sohbet.py` (Gemini API, bulut) ve `lokal.py` (Ollama ile Gemma 4, bilgisayarda internetsiz çalışır). System prompt içerir; Gemini sürümü (`sohbet.py`) ayrıca token takibi yapar. *(Python, google-genai, ollama, python-dotenv)*
  - **Çalıştırmak için:** Gemini sürümü `.env` dosyasında `GEMINI_API_KEY` ister; lokal sürüm Ollama'nın kurulu olmasını ve `ollama pull gemma4:e2b` komutunun çalıştırılmış olmasını ister.

---

Hava durumu verisi: [Open-Meteo.com](https://open-meteo.com/)
