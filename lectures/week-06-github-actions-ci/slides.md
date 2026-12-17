---
marp: true
theme: default
paginate: true
header: "03659331-66: Continuous Integration with GitHub Actions"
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
# 03659331-66: Continuous Integration with GitHub Actions
### ระบบการผสานโค้ดอัตโนมัติ การเขียน Workflow และ Automated Testing
**สัปดาห์ที่ 06**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: Automated Testing & Linting 101
2. ความหมายและคุณค่าของ Continuous Integration (CI) และกฎ 4 ข้อของ Martin Fowler
3. อุปมาและสถาปัตยกรรมของ GitHub Actions
4. โครงสร้างไฟล์ Workflow (`.github/workflows/*.yml`)
5. Parallel Jobs, Caching และ Matrix Strategy (Conceptual)
6. Branch Protection Rules: ประตูตรวจคนเข้าเมืองของโค้ด
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม: Testing & Linting 101
* **Manual Testing (ทดสอบด้วยมือ):** คลิกทดสอบเองทุกรอบ ช้า และอาจหลงลืมจุดสำคัญ
* **Linting (`flake8`, `php -l`):** เปรียบเสมือน **โปรแกรมตรวจตัวสะกดและไวยากรณ์** จับ Syntax Error และรูปแบบโค้ดโดยไม่ต้องรันระบบจริง
* **Unit Testing (`pytest`):** เปรียบเสมือน **เครื่องตรวจข้อสอบอัตโนมัติ** ใช้ `assert` ตรวจผลลัพธ์ของฟังก์ชันและ API หากผิดเพียง 1 เคส ระบบจะรายงานล้มเหลวทันที
---

## Continuous Integration (CI) คืออะไร?
> *"การที่สมาชิกในทีมผสานโค้ดกลับเข้าสู่กิ่งหลัก (main) เป็นประจำอย่างน้อยวันละครั้ง โดยทุกการผสานจะถูกตรวจสอบด้วย Automated Build และ Automated Test แบบอัตโนมัติทันที"*

* **เป้าหมาย:** ค้นหาจุดผิดพลาด (Bugs) ให้เร็วที่สุดตั้งแต่ตอนรวมโค้ด ไม่ใช่ตอนขึ้น Production แล้ว

### กฎ 4 ข้อของ Martin Fowler สู่ CI ที่ประสบความสำเร็จ
1. เก็บซอร์สโค้ดทั้งหมดไว้ใน Repository กลางชุดเดียว (Single Source Repository)
2. ทำให้กระบวนการ Build และ Test เป็นแบบอัตโนมัติทั้งหมด (Automate the Build & Self-Testing)
3. สมาชิกทุกคนรวมโค้ดเข้ากิ่งหลักอย่างสม่ำเสมอทุกวัน (Commit to Mainline Daily)
4. ทุกการ Commit ต้องถูก Build และทดสอบทันที พร้อมรักษาความเร็วของ Build ให้สั้นที่สุด
---

## อุปมา GitHub Actions: สายการผลิตในโรงงาน
* **Workflow:** คู่มือสายการผลิต (`.github/workflows/ci.yml`)
* **Event:** ปุ่มกดเริ่มสายพาน (`push`, `pull_request`)
* **Runner:** คอมพิวเตอร์เช่าชั่วคราวที่ **ล้างเครื่องใหม่ทุกรอบ** (จึงต้องใช้ `actions/checkout@v4` ดึงโค้ดลงมาก่อนเสมอ)
* **Job:** สถานีงาน (รันขนานกันได้ เช่น ตรวจ Backend พร้อมกับตรวจ Frontend)
* **Step:** คำสั่งย่อยที่รันเรียงตามลำดับในแต่ละสถานี
---

## สถาปัตยกรรมของ GitHub Actions
```text
Event (Trigger: Push, PR, Schedule)
  │
  ▼
Workflow (.github/workflows/ci.yml)
  │
  ├── Job 1: Lint & Code Quality (Runner: ubuntu-latest)
  │     ├── Step 1: Checkout Code
  │     ├── Step 2: Set up Python
  │     └── Step 3: Run Flake8
  │
  └── Job 2: Unit Testing (needs: Job 1)
        ├── Step 1: Install Dependencies
        └── Step 2: Run Pytest
```
---

## ตัวอย่าง CI Workflow ใน GitHub Actions
```yaml
name: CI Pipeline

on:
  pull_request:
    branches: [ "main" ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt pytest
      - name: Run Tests
        run: pytest tests/ -v
```
---

## Parallel Jobs, Caching และ Matrix (Conceptual / Optional)
* **Parallel Jobs:** แยก `test-backend` และ `test-frontend` ออกจากกันเพื่อให้รันพร้อมกัน ลดเวลารอ
* **Job Dependency (`needs:`):** สั่งให้ Job `build-verification` รอจนกว่าทั้ง 2 Job ทดสอบจะผ่านก่อนจึงค่อย Build Docker Image
* **Dependency Caching (`cache: "pip"`):** เก็บแพ็กเกจที่ดาวน์โหลดแล้วไว้ใช้ซ้ำในรอบถัดไป
* **Matrix Strategy:** สั่งรัน Job เดียวกันซ้ำหลายรูปแบบอัตโนมัติ (เช่น `service: [backend, frontend]` หรือหลายเวอร์ชันของ Python)
---

## Branch Protection Rules: ห้าม Merge ถ้า CI ไม่ผ่าน
* ป้องกันไม่ให้ใครก็ตาม (รวมถึงอาจารย์หรือหัวหน้าทีม) ลัดขั้นตอน
* **เงื่อนไขสำคัญที่ต้องเปิด:**
  - `Require a pull request before merging`
  - `Require status checks to pass before merging` (ติ๊กเลือกชื่อ Job `test`)
  - `Require branches to be up to date before merging`
* ผลลัพธ์: ปุ่ม **Merge pull request** บน GitHub จะเป็นสีเทากดไม่ได้ จนกว่า GitHub Actions จะขึ้นเครื่องหมายถูกสีเขียว [ผ่าน]