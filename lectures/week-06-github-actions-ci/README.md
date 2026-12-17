# Week 06: Continuous Integration (CI) with GitHub Actions

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจหลักการและวงจรชีวิตของ Continuous Integration (CI):** การรวมโค้ดบ่อยๆ ร่วมกับการทดสอบและตรวจคุณภาพอัตโนมัติ
2. **เข้าใจโครงสร้างสถาปัตยกรรมของ GitHub Actions:** Workflows, Events, Jobs, Steps, Actions และ Runners
3. **กำหนด Trigger Events ได้อย่างแม่นยำ:** `push`, `pull_request`, `schedule (cron)`, `workflow_dispatch` พร้อมการกรอง Paths และ Branches
4. **เขียน CI Workflow สำหรับ Python/FastAPI:** รัน Code Linter (Flake8), Formatting (Black), และ Automated Tests (Pytest)
5. **เพิ่มประสิทธิภาพของ Pipeline ด้วย Matrix Strategy และ Dependency Caching**
6. **ตั้งค่า Branch Protection Rules** เพื่อการันตีว่าโค้ดที่ Test ไม่ผ่านจะไม่มีวันถูก Merge เข้าสู่กิ่ง `main`

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (15 นาที)

### 1. Automated Testing และ Linting 101
ก่อนสร้างระบบ CI นิสิตควรเข้าใจความแตกต่างระหว่างการทดสอบด้วยมือ (Manual Testing) กับการทดสอบอัตโนมัติ (Automated Testing):
* **Linter (เช่น `flake8`, `php -l`) เปรียบเสมือน "โปรแกรมตรวจตัวสะกดและไวยากรณ์ (Spell & Grammar Checker)":** ทำหน้าที่อ่านโค้ดโดยไม่ต้องรันโปรแกรม เพื่อจับจุดผิดพลาดทางไวยากรณ์ (Syntax Error) และรูปแบบการเขียนโค้ดที่ไม่ได้มาตรฐาน (PEP8)
* **Unit Testing (เช่น `pytest`) เปรียบเสมือน "เครื่องตรวจข้อสอบปรนัยอัตโนมัติ":** เป็นการเขียนโค้ดชุดเล็กๆ เพื่อทดสอบฟังก์ชันหรือ API และใช้คำสั่ง `assert` ตรวจว่าผลลัพธ์จริงตรงกับผลลัพธ์ที่คาดหวังหรือไม่ หากผิดแม้แต่ 1 ข้อ ระบบจะแจ้งสถานะล้มเหลว (Fail) ทันที

### 2. อุปมาสถาปัตยกรรม GitHub Actions: "สายการผลิตในโรงงานอัตโนมัติ"
* **Workflow (`.github/workflows/*.yml`):** คือ **คู่มือการทำงานของสายการผลิต**
* **Event (`on: push / pull_request`):** คือ **สวิตช์เปิดสายพาน** เมื่อมีเหตุการณ์ที่กำหนดเกิดขึ้น สายพานจะเริ่มเดินทันที
* **Runner (`ubuntu-latest`):** คือ **เครื่องคอมพิวเตอร์เช่าชั่วคราวบน Cloud ที่ล้างเครื่องเป็นเครื่องเปล่าทุกรอบ** นี่คือเหตุผลว่าทำไมทุก Job ต้องเริ่มต้นด้วยขั้นตอน `actions/checkout@v4` เพื่อดึงซอร์สโค้ดของเราลงมายังเครื่องเปล่าก่อนทำงานเสมอ
* **Job:** คือ **สถานีงาน** (เช่น สถานีตรวจ Backend และสถานีตรวจ Frontend ซึ่งทำงานพร้อมกันได้)
* **Step:** คือ **ขั้นตอนย่อยทีละขั้นภายในสถานีงานนั้น**

---

## 2. Continuous Integration (CI) Philosophy

Continuous Integration ไม่ใช่แค่ "การเขียนสคริปต์รันเทส" แต่เป็น **"วินัยในการพัฒนาซอฟต์แวร์"** ที่สมาชิกในทีมผสานโค้ดเข้าสู่กิ่งหลัก (Trunk/Main) วันละหลายครั้ง โดยทุกการรวมโค้ดจะถูกตรวจสอบด้วยระบบอัตโนมัติทันที:

```text
  [ Developer Machine ]
        │ git push
        ▼
  [ GitHub Repository ]
        │ Trigger Event (e.g., Pull Request opened)
        ▼
  +─────────────────────────────────────────────────────────────+
  |              GitHub Actions CI Pipeline Runner              |
  |                                                             |
  |  1. Checkout Code -> 2. Setup Runtime -> 3. Cache Restore   |
  |                                                             |
  |  4. Code Quality Check (Lint & Format Check: flake8)        |
  |      ├─ [ไม่ผ่าน] Fail? ──> แจ้งเตือน Developer ทันที (Block PR)   |
  |      └─ [ผ่าน] Pass                                             |
  |                                                             |
  |  5. Run Automated Tests (pytest with Test Coverage)         |
  |      ├─ [ไม่ผ่าน] Fail? ──> Fail Fast! บันทึก Error Log            |
  |      └─ [ผ่าน] Pass                                             |
  |                                                             |
  |  6. Build Test (Container Build Verification)               |
  |                                                             |
  +─────────────────────────────────────────────────────────────+
        │ Status Check: SUCCESS [ผ่าน]
        ▼
  [ Allow Merge to Main Branch & Ready for Deployment ]
```

---

## 3. สถาปัตยกรรมของ GitHub Actions (Anatomy of GitHub Actions)

```text
  +-----------------------------------------------------------------------------------+
  | WORKFLOW (ไฟล์ .github/workflows/*.yml)                                           |
  |                                                                                   |
  |  EVENT: on: [push, pull_request]                                                  |
  |                                                                                   |
  |  +---------------------------------------+  +-----------------------------------+ |
  |  | JOB 1: lint-and-test                  |  | JOB 2: build-docker (needs: test) | |
  |  | Runner: runs-on: ubuntu-latest        |  | Runner: runs-on: ubuntu-latest    | |
  |  |                                       |  |                                   | |
  |  |   Step 1: uses: actions/checkout@v4   |  |   Step 1: uses: actions/checkout  | |
  |  |   Step 2: uses: actions/setup-python  |  |   Step 2: run: docker build .     | |
  |  |   Step 3: run: pip install ...        |  +-----------------------------------+ |
  |  |   Step 4: run: pytest                 |                                        |
  |  +---------------------------------------+                                        |
  +-----------------------------------------------------------------------------------+
```

### องค์ประกอบหลัก:
1. **Workflow:** กระบวนการอัตโนมัติที่นิยามไว้ในไฟล์ YAML จัดเก็บในโฟลเดอร์ `.github/workflows/`
2. **Event:** เหตุการณ์ที่ใช้กระตุ้นให้ Workflow เริ่มทำงาน เช่น มีคน Push โค้ด, เปิด PR หรือตามเวลา Cron
3. **Job:** กลุ่มของขั้นตอน (Steps) ที่ทำงานบน **Runner เครื่องเดียวกัน** (โดย Default แต่ละ Job จะรันขนานกัน Parallel เว้นแต่จะระบุ `needs: [job_name]`)
4. **Step:** คำสั่งย่อยที่รันเรียงตามลำดับ อาจเป็น Shell Script (`run: ...`) หรือ Action สำเร็จรูป (`uses: ...`)
5. **Runner:** เครื่อง Server Virtual Machine (เช่น `ubuntu-latest`, `windows-latest`, `macos-latest`) ที่ GitHub จัดเตรียมไว้ให้รันโค้ดชั่วคราว

---

## 4. เคล็ดลับการเพิ่มความเร็ว: Matrix Builds & Caching (ระดับแนวคิด / Conceptual / Optional)

> [!NOTE]
> หัวข้อในส่วนที่ 4 นี้เป็นเนื้อหาระดับแนวคิดและเทคนิคเสริมประสิทธิภาพ (Conceptual / Optional) นิสิตสามารถทำความเข้าใจหลักการทำงานไว้ก่อน และจะนำไปประยุกต์ใช้งานจริงต่อเนื่องในสัปดาห์ที่ 7

### 4.1 Dependency Caching
โดยปกติ Runner จะเป็นเครื่องใหม่เอี่ยมทุกครั้ง ทำให้ต้องดาวน์โหลด `pip install` ใหม่หมดทุกรอบ ซึ่งเสียเวลา การเปิดใช้ Cache จะช่วยจำและโหลดไลบรารีเก่ามาใช้ทันที:
```yaml
- name: Set up Python with Cache
  uses: actions/setup-python@v5
  with:
    python-version: "3.11"
    cache: "pip" #  แคชโฟลเดอร์ pip ตาม hash ของ requirements.txt อัตโนมัติ!
```

### 4.2 Matrix Strategy (การทดสอบแบบหลายเวอร์ชันพร้อมกัน)
ช่วยให้เทสโค้ดบนหลายเวอร์ชันของ Python หรือหลาย OS ขนานกันในคราวเดียว:
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
```

---

## 5. ตัวอย่างไฟล์ CI Workflow สมบูรณ์ (`.github/workflows/ci.yml`)

```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  quality-check:
    name: Code Quality & Unit Tests
    runs-on: ubuntu-latest

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"

      - name: 3. Install Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r sample-app/requirements.txt
          pip install flake8 pytest pytest-cov

      - name: 4. Lint with Flake8 (Static Code Analysis)
        run: |
          # ตรวจจับข้อผิดพลาดระดับไวยากรณ์ (Syntax errors)
          flake8 sample-app/ --count --select=E9,F63,F7,F82 --show-source --statistics
          # ตรวจความเรียบร้อยตามมาตรฐาน PEP8
          flake8 sample-app/ --count --max-complexity=10 --max-line-length=127 --statistics

      - name: 5. Run Automated Unit Tests (Pytest)
        working-directory: sample-app
        run: |
          pytest tests/ -v --cov=src --cov-report=term-missing

      - name: 6. Verify Docker Build
        run: |
          docker build -t test-image:ci sample-app/
```

---

## 6. การบังคับใช้ Branch Protection Rules

การมี CI จะไร้ประโยชน์ทันทีหากนักพัฒนายังสามารถกด `git push origin main` ข้ามการทดสอบได้:

### Checklist การตั้งค่าบน GitHub:
1. ไปที่ **Settings -> Branches -> Add branch protection rule**
2. ระบุ Branch pattern: `main`
3. ติ๊กถูกที่:
   * **`[x] Require a pull request before merging`** (ห้าม Push เข้า main ตรงๆ)
   * **`[x] Require status checks to pass before merging`** (ต้องผ่าน CI ก่อน)
   * เลือก Status Check: `Code Quality & Unit Tests`
   * **`[x] Require branches to be up to date before merging`**

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดแต่ละ Job ใน GitHub Actions ถึงไม่สามารถแชร์ไฟล์ที่สร้างขึ้นระหว่างกันผ่านระบบไฟล์ในเครื่องได้โดยตรง (ทำไมต้องใช้ `actions/upload-artifact`)?
2. หากมี Pull Request เปิดเข้ามา แล้วขั้นตอน Linting ผ่าน แต่ Unit Test พังไป 1 เคส ระบบจะอนุญาตให้ Merge โค้ดได้หรือไม่ หากตั้ง Branch Protection ไว้?
3. Event `on: push` กับ `on: pull_request` ทำงานแตกต่างกันอย่างไรในมุมมองของการทดสอบโค้ดก่อนการรวมกิ่ง?
