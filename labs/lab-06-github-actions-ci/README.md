# Lab 06: Continuous Integration (CI) with GitHub Actions (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจโครงสร้างของ GitHub Actions (Workflows, Events, Jobs, Steps, Runners, Matrix)
2. เขียน Automated CI Workflow สำหรับสถาปัตยกรรม **Multi-Tier Stack (Frontend: PHP + Backend: Python FastAPI)**
3. ตรวจสอบคุณภาพโค้ด (Linting) และรัน Automated Tests แบบคู่ขนาน (Parallel Jobs) ทั้งฝั่งหน้าบ้านและหลังบ้าน
4. ตั้งค่า Branch Protection Rule เพื่อบังคับให้สถานะการทดสอบทั้งสองส่วนผ่าน (Green Build) ก่อนอนุญาตให้ Merge เข้ากิ่ง `main`

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้ (จุดเริ่มต้นของ CI/CD Project)
* **รูปแบบการใช้งาน: จำเป็นต้องใช้ Repository ตัวอย่าง (Sample App Repository)**
* **คำชี้แจงสำคัญ:** เพื่อให้นิสิตมุ่งเน้นการเรียนรู้เรื่อง Pipeline Engineering และ Automated Testing อย่างเต็มที่ โดยไม่ต้องเสียเวลาเขียนโค้ดระบบเว็บ 2-Tier และชุดทดสอบขึ้นเองตั้งแต่ศูนย์:
  1. ให้นิสิตสร้าง Repository ใหม่บน GitHub ของตนเอง ตั้งชื่อว่า `devops-my-app`
  2. คัดลอกซอร์สโค้ดจากโฟลเดอร์ **`sample-app/`** ของรายวิชา (ซึ่งมีทั้ง PHP Frontend, Python Backend, Dockerfile, และ Automated Unit Tests พร้อมใช้งาน) เข้าไปวางเป็นโค้ดตั้งต้นใน Repository `devops-my-app`
  3. **หมายเหตุ:** นิสิตจะใช้ Repository `devops-my-app` นี้เป็นแกนหลักในการทำแล็บต่อเนื่องใน **Lab 07 (GHCR), Lab 09 (CD Pipeline), และ Lab 14 (DevSecOps)** ตลอดครึ่งหลังของภาคการศึกษา

---

## โครงสร้างแอปพลิเคชัน Multi-Tier ใน Lab นี้

ในสถาปัตยกรรมจริง ซอฟต์แวร์มักประกอบด้วยหลายส่วนทำงานร่วมกัน ในแล็บนี้เราจำลองระบบ 2 ส่วน:
* **Frontend Tier (หน้าบ้าน - PHP 8.2):** รับผิดชอบหน้าเว็บส่วนต่อประสานผู้ใช้ อยู่ในโฟลเดอร์ `frontend/`
* **Backend Tier (หลังบ้าน - Python FastAPI):** รับผิดชอบการประมวลผล Business Logic และ REST API อยู่ในโฟลเดอร์ `backend/`

หน้าที่ของ **CI Pipeline** คือต้องตรวจสอบความถูกต้องของโค้ด **ทั้งสองส่วน** อัตโนมัติทุกครั้งที่มีการเปิด Pull Request หรือ Push โค้ดใหม่

---

## ขั้นตอนการปฏิบัติการ

### 1. ทดสอบรันการตรวจสอบในเครื่อง Windows (Local Pre-commit Testing)

ก่อน Push โค้ดขึ้นคลาวด์ นิสิตควรทดสอบความพร้อมในเครื่อง Windows ก่อน:

#### 1.1 ตรวจสอบฝั่ง Backend (Python FastAPI):

> [!NOTE]
> **ทำความเข้าใจ `.venv` (Python Virtual Environment):** คือกล่องจำลองสภาพแวดล้อม Python แยกเฉพาะโปรเจกต์นี้ เพื่อไม่ให้ไลบรารีที่ติดตั้ง (เช่น `fastapi`, `pytest`, `flake8`) ไปตีกับโปรเจกต์อื่นในเครื่อง Windows ของนิสิต
>
> **หากเปิดใช้งาน `.venv` แล้วพบข้อความแจ้งเตือน Execution Policy บน PowerShell:**  
> ให้รันคำสั่งอนุญาตเฉพาะผู้ใช้ปัจจุบันหนึ่งครั้งก่อน แล้วจึงรัน `Activate.ps1` ใหม่อีกครั้ง:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

เปิด Windows Terminal (PowerShell) ที่โฟลเดอร์ `backend`:
```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt

# 1. รัน Linter ตรวจสอบรูปแบบและ Syntax
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

# 2. รัน Automated Unit Tests
pytest tests/ -v
```

#### 1.2 ตรวจสอบฝั่ง Frontend (PHP):
หากเครื่อง Windows มี PHP ติดตั้งอยู่แล้ว สามารถรัน `php tests/test_syntax.php` ได้ทันที หรือทดสอบผ่าน Docker ได้อย่างง่ายดาย:
```powershell
cd ../frontend
docker run --rm -v ${PWD}:/app -w /app php:8.2-cli php tests/test_syntax.php
```
* **ผลลัพธ์ที่ถูกต้อง:** `[ผ่าน] Syntax OK: index.php` และ `All PHP Frontend tests passed successfully!`

---

### 2. สร้างไฟล์ GitHub Actions CI Workflow (ออกแบบแบบค่อยเป็นค่อยไป)

เพื่อให้เข้าใจโครงสร้างของ Pipeline ได้ชัดเจน เราจะแบ่งการทำงานออกเป็น 3 ระยะเชื่อมต่อกันในไฟล์ `.github/workflows/ci.yml`:
1. **ระยะที่ 1 (Single Job พื้นฐาน):** ตรวจสอบโค้ดฝั่ง Backend (`test-backend`) ด้วย Linter (`flake8`) และ Unit Test (`pytest`)
2. **ระยะที่ 2 (ขยายเป็น Parallel Jobs):** เพิ่ม Job ตรวจสอบฝั่ง Frontend (`test-frontend`) ให้รันขนานกับ Backend พร้อมกันเพื่อลดเวลารอ
3. **ระยะที่ 3 (Build Verification):** เพิ่ม Job `build-verification` ที่ระบุ `needs: [test-backend, test-frontend]` เพื่อยืนยันว่า Dockerfile ของทั้งสองส่วนสามารถ Build ได้จริงหลังจากการทดสอบผ่านครบถ้วน

สร้างโฟลเดอร์และไฟล์ `.github/workflows/ci.yml` ในโฟลเดอร์โปรเจกต์หลักด้วยคำสั่ง PowerShell:
```powershell
cd ..
New-Item -ItemType Directory -Force -Path .github/workflows
code .github/workflows/ci.yml
```

ใส่เนื้อหา Pipeline ตรวจสอบทั้ง Frontend และ Backend:
```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [ "main", "develop" ]
  pull_request:
    branches: [ "main" ]

jobs:
  # ==========================================================
  # Job 1: ตรวจสอบความถูกต้องของ Backend (Python FastAPI)
  # ==========================================================
  test-backend:
    name: 1. Backend Tests (Python)
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: backend

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"
          cache-dependency-path: backend/requirements.txt

      - name: 3. Install Python Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: 4. Code Quality & Syntax Check (Flake8)
        run: |
          flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

      - name: 5. Run Backend Unit Tests (Pytest)
        run: |
          pytest tests/ -v

  # ==========================================================
  # Job 2: ตรวจสอบความถูกต้องของ Frontend (PHP)
  # ==========================================================
  test-frontend:
    name: 2. Frontend Tests (PHP)
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up PHP 8.2
        uses: shivammathur/setup-php@v2
        with:
          php-version: '8.2'

      - name: 3. PHP Syntax & Sanity Check
        run: |
          php -l src/index.php
          php tests/test_syntax.php

  # ==========================================================
  # Job 3: ตรวจสอบว่า Dockerfile ทั้ง 2 ส่วน Build ผ่านจริง
  # ==========================================================
  build-verification:
    name: 3. Verify Docker Image Builds
    needs: [test-backend, test-frontend]
    runs-on: ubuntu-latest
    strategy:
      matrix:
        service: [backend, frontend]

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: 3. Build Container Image (${{ matrix.service }})
        uses: docker/build-push-action@v5
        with:
          context: ./${{ matrix.service }}
          push: false
          tags: devops-${{ matrix.service }}:test
```

---

### 3. Push ขึ้น GitHub และสังเกตการณ์ Workflow
เปิด PowerShell แล้วรันคำสั่ง:
```powershell
git add .
git commit -m "ci: add multi-tier CI pipeline for PHP frontend and Python backend"
git push origin main
```

1. ไปที่หน้า GitHub Repository คลิกแท็บ **Actions**
2. คลิกดู Workflow ที่เพิ่งถูก Trigger
3. **สังเกตการณ์การทำงาน:**
   * สังเกตว่า Job `1. Backend Tests (Python)` และ `2. Frontend Tests (PHP)` จะรัน**คู่ขนานกัน (In Parallel)** เพื่อประหยัดเวลา
   * เมื่อทั้ง 2 Jobs ผ่านเรียบร้อยแล้ว Job `3. Verify Docker Image Builds` จึงจะเริ่มทำงานต่อ เพื่อคอมไพล์ตรวจสอบ Container Image ของทั้ง 2 Service

---

### 4. ทดลองจำลองกรณี CI พัง (Failing Test) และตั้งค่า Branch Protection
1. สร้าง Branch ใหม่ใน PowerShell:
   ```powershell
   git checkout -b test/simulate-ci-failure
   ```
2. แก้ไขโค้ดให้ผิดพลาด:
   * **ฝั่ง Frontend:** ลองทำให้เกิด Syntax Error **ภายในแท็ก `<?php ... ?>`** ของไฟล์ `frontend/src/index.php` (เช่น ลบเครื่องหมายเซมิโคลอน `;` ท้ายบรรทัด `$backend_online = false;` ให้เหลือเพียง `$backend_online = false` เนื่องจากข้อความที่พิมพ์นอกแท็ก PHP จะถูกมองเป็น HTML ปกติและไม่ทำให้ `php -l` แจ้งข้อผิดพลาด)
   * หรือ **ฝั่ง Backend:** จงใจเปลี่ยนค่า Assertion ใน `backend/tests/test_main.py` (เช่น เปลี่ยน `assert response.status_code == 200` เป็น `404`)
3. Commit และ Push ขึ้น GitHub:
   ```powershell
   git add .
   git commit -m "test: simulate intentional syntax failure"
   git push -u origin test/simulate-ci-failure
   ```
4. เปิด Pull Request บน GitHub จะสังเกตเห็นว่า Workflow ทำงานและขึ้นเครื่องหมายกากบาทสีแดง (Failed) ที่ Step ที่มีปัญหา
5. **ตั้งค่า Branch Protection Rule บน GitHub:**
   - ไปที่ **Settings -> Branches -> Add branch protection rule**
   - Branch name pattern: `main`
   - ติ๊กเลือก:
     - `Require a pull request before merging`
     - `Require status checks to pass before merging` -> ค้นหาและเลือกทั้ง 2 เช็ค:
       - `1. Backend Tests (Python)`
       - `2. Frontend Tests (PHP)`
   - กด **Create** หรือ **Save Changes**
   - ในหน้า Pull Request จะพบว่าปุ่ม **Merge** ถูกล็อกไม่ให้กดอย่างเด็ดขาดจนกว่าผู้พัฒนาจะแก้ไขโค้ดให้เทสต์ผ่านครบทุกส่วน!

---

## งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ GitHub Actions Run ที่แสดงสถานะผ่านสำเร็จครบทั้ง 3 Jobs (สีเขียว [ผ่าน])
2. ถ่ายภาพหน้าจอ Pull Request ที่ถูกระบบ Branch Protection บล็อกไว้เมื่อเกิดข้อผิดพลาดในการทดสอบ
