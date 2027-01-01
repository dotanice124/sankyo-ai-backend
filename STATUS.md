# sankyo-ai-backend (ผลงานที่ผ่านมา)

อัปเดต: 2027-01-01 · งานเก่า เก็บไว้เป็นผลงาน ไม่ได้พัฒนาต่อ

API แชต AI สำหรับเว็บไซต์บริษัท ใช้ FastAPI + Gemini
- `GET /` เช็กว่าเซิร์ฟเวอร์ทำงาน
- `POST /api/chat` รับ `question` ตอบกลับ `reply`
- คีย์อ่านจาก environment variable `GEMINI_API_KEY`

ถ้าจะนำกลับมาใช้: เปลี่ยนรุ่น AI ก่อน เพราะ `gemini-1.5-flash` ปิดให้บริการแล้ว
