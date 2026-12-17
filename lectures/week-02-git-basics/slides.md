---
marp: true
theme: default
paginate: true
header: "03659331-66: Version Control with Git"
footer: "วท.บ. วิทยาการและเทคโนโลยีดิจิทัล | มหาวิทยาลัยเกษตรศาสตร์ ศรีราชา"
style: |
  section {
    font-family: 'Sarabun', 'Helvetica Neue', Arial, sans-serif;
    font-size: 24px;
    padding: 40px;
  }
  h1 {
    color: #1a73e8;
  }
  h2 {
    color: #202124;
    border-bottom: 2px solid #1a73e8;
    padding-bottom: 8px;
  }
  footer {
    font-size: 14px;
    color: #5f6368;
  }
  header {
    font-size: 14px;
    color: #5f6368;
  }
  code {
    background-color: #f1f3f4;
    color: #c5221f;
  }
---

<!-- _class: lead -->
# 03659331-66: Version Control with Git
### พื้นฐานระบบควบคุมเวอร์ชันและการทำงานกับ Git CLI
**สัปดาห์ที่ 02**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ทำความรู้จัก Version Control System (VCS)
2. Centralized VCS vs Distributed VCS
3. สถาปัตยกรรมภายในของ Git: The Three States
4. คำสั่งพื้นฐานที่ใช้ในชีวิตจริง
5. การเขียน `.gitignore` อย่างมีประสิทธิภาพ
6. การเชื่อมต่อกับ GitHub ผ่าน SSH Key
---

## ทำไมต้องใช้ Version Control?
* **ปัญหาถ้าไม่ใช้ VCS:**
  - `final_v1.zip`, `final_v2_edit.zip`, `final_v3_really_final.zip`
  - ไม่รู้ว่าใครแก้บรรทัดไหน แก้อะไรไป เมื่อไหร่
  - ไฟล์ชนกัน เซฟทับงานเพื่อนสูญหาย
* **คุณประโยชน์ของ Git:**
  - บันทึกประวัติศาสตร์การเปลี่ยนแปลงของโค้ดแบบ Time Machine
  - ย้อนกลับ (Rollback) ไปยังเวอร์ชันที่ทำงานได้ทันที
  - รองรับการทำงานร่วมกันเป็นทีมขนาดใหญ่
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมา 4 พื้นที่ของ Git และไฟล์ซ่อน
* **Working Directory (โต๊ะทำงาน):** ไฟล์ที่เรากำลังเปิดแก้ไขอยู่ในเครื่อง
* **Staging Area (`git add` - ตะกร้าเลือกไฟล์):** หยิบเฉพาะไฟล์ที่พร้อมแล้วใส่ตะกร้าเตรียมบันทึก
* **Local Repository (`git commit` - จุดเซฟในเครื่อง):** บันทึกเป็นจุดเซฟถาวรพร้อมข้อความอธิบาย
* **Remote Repository (`git push` - คลาวด์สำรอง):** อัปโหลดจุดเซฟขึ้น GitHub เพื่อสำรองและแชร์งาน
* **ไฟล์ซ่อน (Dotfiles):** ไฟล์ที่ขึ้นต้นด้วยจุด (`.` เช่น `.git`, `.gitignore`, `.env`) คือไฟล์ระบบ/ตั้งค่า
* **Conventional Commits เบื้องต้น:** ขึ้นต้นข้อความด้วย `feat:` (เพิ่มฟีเจอร์), `fix:` (แก้บั๊ก), หรือ `chore:` (งานตั้งค่า/เอกสาร)
---

## สถาปัตยกรรม Git: The Three States
```text
+--------------------+      git add      +--------------------+
| Working Directory  | ================> |   Staging Area     |
| (ไฟล์ที่เรากำลังแก้)  |                   |   (Index/เตรียมเก็บ) |
+--------------------+                   +--------------------+
                                                   ||
                                                   || git commit
                                                   \/
+--------------------+     git push      +--------------------+
| Remote Repository  | <================ |  Local Repository  |
| (เช่น บน GitHub)    |                   |  (.git directory)  |
+--------------------+                   +--------------------+
```
---

## คำสั่งพื้นฐานที่ใช้บ่อยที่สุด
```bash
# เริ่มต้นและตรวจสอบ
git init                  # สร้าง repository ใหม่
git status                # เช็คสถานะไฟล์ (untracked / modified / staged)
git log --oneline --graph # ดูประวัติ commit สวยงาม

# การบันทึกการเปลี่ยนแปลง
git add <filename>        # เอาไฟล์เข้า Staging (หรือ git add .)
git commit -m "feat: add user login API"

# การดูความแตกต่าง
git diff                  # ดูสิ่งที่เปลี่ยนใน Working Directory
git diff --staged         # ดูสิ่งที่ staged ไว้ก่อน commit
```
---

## การเขียน `.gitignore` ที่ถูกต้อง
* **สิ่งที่ไม่ควรนำขึ้น Git เด็ดขาด:**
  - ไฟล์ Dependencies (เช่น `node_modules/`, `venv/`)
  - ไฟล์ Environment / รหัสผ่าน (เช่น `.env`, `secrets.yaml`)
  - ไฟล์ชั่วคราวและ Cache (เช่น `__pycache__/`, `.DS_Store`, `*.log`)
  - ผลลัพธ์จากการ Build (เช่น `dist/`, `build/`, `*.exe`)

> **กฎเหล็ก DevOps:** หากเผลอ commit รหัสผ่านขึ้น GitHub แม้จะลบใน commit ถัดไป ประวัติศาสตร์ของ Git จะยังคงจำรหัสนั้นไว้ตลอดกาล!
---

## สรุปและ Lab 02 Preview
* วันนี้เราจะฝึกใช้ Git CLI แบบลงมือจริง
* ฝึกใช้คำสั่ง `init`, `add`, `commit`, `log`, `diff`
* ผูก Local Repo เข้ากับ Remote GitHub ผ่าน SSH Key
* ตั้งค่า `.gitignore` เพื่อเตรียมความพร้อมสำหรับโปรเจกต์ถัดไป