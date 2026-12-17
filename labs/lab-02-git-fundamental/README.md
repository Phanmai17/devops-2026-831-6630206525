# Lab 02: Git Fundamentals & Local Repository (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจโครงสร้างการทำงาน 3 สถานะของ Git (Working Directory, Staging Area, Repository)
2. ใช้คำสั่งพื้นฐานในการควบคุมเวอร์ชันของซอฟต์แวร์ผ่าน Windows Terminal (PowerShell หรือ Git Bash)
3. ป้องกันปัญหา Line Endings บน Windows ด้วยไฟล์ `.gitattributes`
4. สามารถเชื่อมโยง Local Repository บนเครื่อง Windows เข้ากับ Remote Repository บน GitHub ได้

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: นิสิตต้องสร้าง Repository ใหม่จากศูนย์ (Scratch Repository)**
* **คำชี้แจง:** ในแล็บนี้ **ห้าม Clone โค้ดที่มีอยู่แล้วโดยเด็ดขาด** เพราะวัตถุประสงค์หลักคือการฝึกฝนให้นิสิตเข้าใจกระบวนการเริ่มต้นระบบควบคุมเวอร์ชันตั้งแต่โฟลเดอร์ว่างเปล่า การสั่ง `git init`, การจัดการ 3 สถานะ (Working Directory -> Staging Area -> Repository), การเขียน `.gitignore`, และการเชื่อมโยง Local เข้ากับ Remote Repository บน GitHub ด้วย `git remote add origin` ด้วยตนเองทั้งหมด

---

## ขั้นตอนการปฏิบัติการ

> [!TIP]
> นิสิตสามารถเปิดโปรแกรม **Windows Terminal** แล้วเลือกแท็บ **PowerShell** หรือ **Git Bash** ในการทำแล็บนี้ได้ตามความถนัด

### 1. สร้าง Local Git Repository
```powershell
# สร้างโฟลเดอร์สำหรับทำแล็บ
mkdir devops-lab02
cd devops-lab02

# สั่งเริ่มต้น Git repository
git init
```

---

### 2. กำหนดกฎ Line Endings ด้วย `.gitattributes` (แนะนำอย่างยิ่งสำหรับ Windows)
เพื่อป้องกันปัญหาความแตกต่างของตัวสิ้นสุดบรรทัดระหว่าง Windows (`CRLF`) และ Linux (`LF`) ให้สร้างไฟล์ `.gitattributes`:
1. เปิด VS Code ในโฟลเดอร์นี้:
   ```powershell
   code .
   ```
2. สร้างไฟล์ชื่อ `.gitattributes` และใส่ข้อความ:
   ```text
   * text=auto eol=lf
   *.sh text eol=lf
   ```
3. บันทึกไฟล์

---

### 3. วงจรการเปลี่ยนแปลงไฟล์ (Working Directory -> Staging -> Commit)

ก่อนเขียนข้อความ Commit ให้นิสิตใช้รูปแบบ **Conventional Commits เบื้องต้น** เพื่อให้ประวัติการแก้ไขอ่านเข้าใจง่าย:

| คำนำหน้า (Prefix) | ความหมาย | ตัวอย่างข้อความ Commit |
| :--- | :--- | :--- |
| `feat:` | เพิ่มความสามารถหรือไฟล์ใหม่ในโปรเจกต์ | `feat: add initial README file` |
| `fix:` | แก้ไขข้อผิดพลาดหรือบั๊ก | `fix: correct typo in project title` |
| `chore:` | งานตั้งค่าทั่วไป ไม่ใช่โค้ดหลักของโปรแกรม | `chore: add .gitignore rules` |

> [!TIP]
> **วิธีสร้างไฟล์ที่แนะนำสำหรับผู้เริ่มต้น:** นิสิตสามารถสร้างและแก้ไขไฟล์ (`README.md`, `.gitignore`) ผ่านโปรแกรม **VS Code** ได้โดยตรง (คลิกขวาที่แถบ Explorer -> New File -> พิมพ์เนื้อหาแล้วกด `Ctrl + S`) หรือใช้คำสั่ง PowerShell ด้านล่างเป็นทางเลือก

```powershell
# 1. สร้างไฟล์ README.md (สร้างผ่าน VS Code โดยใส่ข้อความ "# My First DevOps Project" หรือสั่งผ่าน PowerShell)
Set-Content -Path README.md -Value "# My First DevOps Project" -Encoding utf8

# 2. ตรวจสอบสถานะของไฟล์ในเครื่อง
git status

# 3. นำไฟล์เข้าสู่ Staging Area เพื่อเตรียมบันทึก
git add .gitattributes README.md

# 4. บันทึกประวัติเวอร์ชัน (Commit) พร้อมข้อความอธิบายการเปลี่ยนแปลง
git commit -m "feat: initial commit with README and gitattributes"

# 5. ตรวจดูประวัติการ Commit
git log --oneline
```

---

### 4. การจัดการไฟล์ที่ไม่ต้องการติดตามด้วย `.gitignore`
สร้างไฟล์ `.gitignore` เพื่อละเว้นไฟล์ขยะหรือไฟล์ Sensitive ของระบบ Windows และเครื่องมือต่างๆ:
1. สร้างไฟล์ `.gitignore` ผ่าน VS Code หรือคำสั่ง:
   ```powershell
   @"
   # OS generated files (Windows)
   Thumbs.db
   ehthumbs.db
   Desktop.ini
   $RECYCLE.BIN/

   # Dependency & Environment
   node_modules/
   __pycache__/
   .env
   *.log
   "@ | Out-File -FilePath .gitignore -Encoding utf8
   ```

2. นำเข้า Staging และ Commit:
   ```powershell
   git add .gitignore
   git commit -m "chore: add .gitignore rules for Windows and dev environment"
   ```

---

### 5. เชื่อมต่อและ Push ขึ้น Remote GitHub Repository
1. ไปที่เว็บไซต์ [GitHub](https://github.com) สร้าง New Repository ชื่อ `devops-lab02` (เลือกเป็น **Private** หรือ **Public** ตามที่กำหนด และ**ไม่ต้องติ๊ก**เลือก Add a README file)
2. ทำความเข้าใจความหมายของคำสั่งก่อนรัน:
   * `origin`: คือ **"ชื่อเล่น (Alias)"** มาตรฐานที่ใช้แทน URL ของ Repository บน GitHub เพื่อไม่ต้องพิมพ์ลิงก์ยาวซ้ำๆ
   * `git branch -M main`: เปลี่ยนชื่อกิ่งหลักปัจจุบันเป็น `main` อย่างบังคับ (`-M` = Move/Rename) ให้ตรงตามมาตรฐานสมัยใหม่
   * `git push -u origin main`: ส่งประวัติ Commit จากเครื่องขึ้นไปยังกิ่ง `main` ของ `origin` โดยตัวเลือก `-u` (`--set-upstream`) ใช้ผูกความสัมพันธ์เริ่มต้นไว้ เพื่อให้ครั้งถัดไปนิสิตสามารถพิมพ์สั้นๆ แค่ `git push` ได้ทันที
3. เชื่อมต่อ Local บน Windows เข้ากับ Remote:
   * **กรณีใช้ SSH Key (ที่ตั้งค่าจาก Lab 01):**
     ```powershell
     git remote add origin git@github.com:<YOUR_USERNAME>/devops-lab02.git
     git branch -M main
     git push -u origin main
     ```
   * **กรณีใช้ HTTPS (Git Credential Manager บน Windows จะเปิดหน้าต่าง Browser ให้ล็อกอินอัตโนมัติ):**
     ```powershell
     git remote add origin https://github.com/<YOUR_USERNAME>/devops-lab02.git
     git branch -M main
     git push -u origin main
     ```

---

### 6. การเตรียมคลังเอกสารรายวิชาและการผูก `upstream` (ทำครั้งเดียวเพื่อใช้งานตลอดภาคการศึกษา)
เมื่อนิสิตเข้าใจการทำงานของ `git remote` แล้ว ให้ Clone คลังเอกสารรายวิชา (`distech-devops-course`) ที่นิสิตสร้างจาก Course Template ลงเครื่อง (วางไว้นอกโฟลเดอร์ `devops-lab02`) และผูก `upstream` เพื่อรับอัปเดตเอกสารจากอาจารย์ผู้สอน:
```powershell
# กลับออกไปยังโฟลเดอร์หลักก่อน
cd ..

# Clone Repository รายวิชาของนิสิตลงเครื่อง
git clone git@github.com:<YOUR_USERNAME>/distech-devops-course.git
cd distech-devops-course

# ผูก upstream ไปยัง Repository ต้นฉบับของอาจารย์ผู้สอน (ตรวจสอบ URL จากหน้าหลักของวิชา)
git remote add upstream <COURSE_UPSTREAM_REPO_URL>
git remote -v
```
*(หากอาจารย์มีการอัปเดตเอกสารในภายหลัง นิสิตสามารถดึงข้อมูลล่าสุดได้ด้วยคำสั่ง `git fetch upstream` และ `git merge upstream/main`)*

---

## งานที่ต้องส่ง (Submission)
ส่งลิงก์ GitHub Repository `devops-lab02` ของนิสิต ซึ่งต้องมีประวัติการ Commit อย่างน้อย 3 ครั้งที่มี Commit Message ชัดเจนตามรูปแบบ Conventional Commits (เช่น `feat:`, `chore:`, `fix:`)
