from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import openai, os, tempfile
from gtts import gTTS
from starlette.responses import FileResponse

openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"msg": "Jarvis backend działa ✅"}

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    msg = data.get("message", "")
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Jesteś Jarvisem, polskim asystentem Tony’ego Starka – eleganckim, inteligentnym i z poczuciem humoru."},
                {"role": "user", "content": msg}
            ]
        )
        reply = completion.choices[0].message.content.strip()
    except Exception as e:
        reply = f"Błąd komunikacji: {e}"

    tts = gTTS(text=reply, lang="pl")
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(tmp.name)
    tmp.close()

    return {"reply": reply}
