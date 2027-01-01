import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

# เปิดระบบ CORS เพื่อให้เว็บไซต์ ITOPPLUS ของคุณเรียกใช้งานได้
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ดึง API Key จากระบบรักษาความปลอดภัยของ Render
API_KEY = os.environ.get("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)

class ChatRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"status": "Sankyo AI Backend is running perfectly!"}

@app.post("/api/chat")
async def chat_with_gemini(request: ChatRequest):
    if not API_KEY:
        raise HTTPException(status_code=500, detail="API Key is missing!")
        
    try:
        # เรียกใช้งานโมเดล Gemini
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # กำหนดบทบาทให้ AI เป็นพนักงานของ Sankyo Alumi
        prompt = (
            "คุณคือผู้เชี่ยวชาญด้านประตูและหน้าต่างอะลูมิเนียมของแบรนด์ Sankyo Alumi ประเทศไทย "
            "จงตอบคำถามต่อไปนี้อย่างสุภาพ เป็นมืออาชีพ สั้นกระชับอ่านง่าย และให้ข้อมูลทางเทคนิคที่ถูกต้อง "
            f"คำถามจากลูกค้า: {request.question}"
        )
        
        response = model.generate_content(prompt)
        
        return {"reply": response.text}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Error: {str(e)}")