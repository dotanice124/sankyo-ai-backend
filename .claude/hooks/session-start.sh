#!/usr/bin/env bash
# บอก Claude ตอนเปิดเซสชันว่ารันที่ไหน และมี branch ไหนเพิ่งขยับ ข้อความที่พิมพ์ออกจะเข้าไปใน context
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
if [ "$CLAUDE_CODE_REMOTE" = "true" ]; then
  echo "เซสชันนี้รันบนคลาวด์: ไฟล์ที่ไม่ได้ push หรือใส่ Google Drive อาจหาย ดูเครื่องที่เปิดได้จาก origin ของเซสชัน (ios/android = มือถือ)"
else
  echo "เซสชันนี้รันบนคอม: มือถือมองไม่เห็นไฟล์ในเครื่องนี้ จนกว่าจะ push หรือใส่ Google Drive"
fi
export GIT_TERMINAL_PROMPT=0
git fetch -q origin 2>/dev/null || echo "ดึงข้อมูลจาก GitHub ไม่ได้ รายการด้านล่างอาจไม่ล่าสุด"
echo "branch ที่ขยับล่าสุดบน GitHub:"
git for-each-ref --sort=-committerdate --count=5 --format='- %(refname:lstrip=3) (%(committerdate:relative)) %(subject)' refs/remotes/origin 2>/dev/null | grep -v '^- HEAD '
n=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
[ "$n" != "0" ] && echo "มีไฟล์ที่ยังไม่ commit ในเครื่องนี้ $n รายการ"
echo "ก่อนเริ่มงาน: อ่าน \"บันทึกล่าสุด\" ในหน้า Notion \"สถานะงานทั้งหมด\" ตาม CLAUDE.md"
exit 0
