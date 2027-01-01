# สถานะงาน: sankyo-ai-backend

อัปเดต: 2027-01-01 (สรุปจากโค้ดใน repo ยังไม่ได้ทดสอบเซิร์ฟเวอร์จริง)

## คืออะไร
API แชต AI สำหรับเว็บ SankyoAlumi Thailand ใช้ FastAPI + Gemini
- `GET /` เช็กว่าเซิร์ฟเวอร์ทำงาน
- `POST /api/chat` รับ `question` ตอบกลับ `reply`
- คีย์อ่านจาก environment variable `GEMINI_API_KEY` (ตามคอมเมนต์ในโค้ด ตั้งไว้บน Render)

## ล่าสุด
- 2026-05-19 อัปโหลด `main.py` และ `requirements.txt`
- 2026-11-28 เพิ่มแบบฟอร์มตรวจนับสต็อก `docs/stock-check-sheet.xlsx` อยู่ใน branch `claude/stock-check-document-7934e5` ยังไม่ได้ merge

## ต้องทำต่อ
- [ ] เปลี่ยนรุ่น AI: โค้ดเรียก `gemini-1.5-flash` ซึ่ง Google ปิดไปแล้ว แชตน่าจะตอบ error
- [ ] ทดสอบ `/api/chat` บนเซิร์ฟเวอร์จริงหลังเปลี่ยนรุ่น
- [ ] ระบุเวอร์ชันแพ็กเกจใน `requirements.txt`
- [ ] ตัดสินใจว่าจะ merge แบบฟอร์มสต็อกเข้า main หรือย้ายไปเก็บที่อื่น

## วิธีใช้ไฟล์นี้
- **ก่อนเริ่มงาน:** `git pull` แล้วอ่านไฟล์นี้
- **จบงาน:** แก้หัวข้อ "ล่าสุด" กับ "ต้องทำต่อ" แล้ว commit และ push พร้อมโค้ด
- ห้ามใส่รหัสผ่าน API key หรือข้อมูลลูกค้าในไฟล์นี้
