from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/demo", response_class=HTMLResponse)
def demo(request: Request):
    return templates.TemplateResponse("demo.html", {"request": request})

@app.post("/ask")
async def ask_ai(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    prompt = f"""
あなたは小規模事業者向けの問い合わせ対応AIです。
以下の問い合わせ内容を理解し、
1. お客様向けの簡潔な返信
2. 管理者向けの3行要約
を作成してください。

問い合わせ内容:
{user_message}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response.choices[0].message.content

    return JSONResponse({
        "result": answer
    })
