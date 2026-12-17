# DevOps Multi-Tier Sample Application (PHP + Python FastAPI)

โปรเจกต์ตัวอย่างสำหรับใช้ประกอบการเรียนวิชา **03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
ออกแบบตามสถาปัตยกรรม 2-Tier Distributed Application:
* **Frontend (หน้าบ้าน):** PHP 8.2 + Apache ให้บริการหน้าเว็บ Dashboard แบบ Responsive
* **Backend (หลังบ้าน):** Python 3.11 + FastAPI ให้บริการ RESTful API

---

## โครงสร้างโฟลเดอร์

```text
sample-app/
├── backend/                  # REST API Service (Python FastAPI)
│   ├── Dockerfile            # Container specification สำหรับ Backend
│   ├── requirements.txt      # Python dependencies
│   ├── src/                  # Source code (main.py)
│   └── tests/                # Automated Unit Tests (pytest)
├── frontend/                 # Web Interface (PHP 8.2)
│   ├── Dockerfile            # Container specification สำหรับ Frontend
│   ├── src/                  # PHP source code (index.php)
│   └── tests/                # Automated PHP Syntax Tests (test_syntax.php)
├── docker-compose.yml        # Multi-container orchestration
├── README.md
└── .github/workflows/
    ├── ci.yml                # Multi-service Continuous Integration pipeline (ใช้ตั้งแต่ Lab 06)
    └── cd.yml.example        # ต้นแบบ Continuous Deployment pipeline (เปลี่ยนชื่อเป็น cd.yml ใน Lab 09)
```

---

## เส้นทางการไหลของคำขอ (Request Flow Diagram)

เพื่อให้เข้าใจความแตกต่างระหว่างการใช้งานจากเบราว์เซอร์ (Client-side) กับการสื่อสารระหว่างคอนเทนเนอร์ภายใน Docker Network (Server-side) ให้พิจารณาแผนภาพต่อไปนี้:

```text
  [ เบราว์เซอร์บนเครื่องนิสิต ]
             │
             │  1. เปิดเว็บ http://localhost:8000 (Client-side)
             ▼
  +-------------------------------------------------------------------+
  |  Docker Bridge Network (devops-network)                           |
  |                                                                   |
  |   +--------------------------+      2. PHP curl เรียกภายใน       |
  |   |  frontend (PHP + Apache) | ──── http://backend:8080 ────┐     |
  |   |  Port 8000 (Host) -> 80  |                              ▼     |
  |   +--------------------------+      +--------------------------+  |
  |                                     |  backend (Python FastAPI)|  |
  |                                     |  Port 8080 (Host) -> 8080|  |
  |                                     +--------------------------+  |
  +-------------------------------------------------------------------+
```

* **เหตุผลที่เบราว์เซอร์ใช้ `localhost:8000`:** เบราว์เซอร์ทำงานบนเครื่อง Windows ของนิสิต จึงต้องเรียกผ่านพอร์ตที่เปิดออกมายังเครื่องโฮสต์
* **เหตุผลที่โค้ด PHP ใช้ `http://backend:8080`:** โค้ด PHP ทำงานอยู่ภายใน Container ในวงเครือข่าย `devops-network` จึงสามารถเรียกชื่อ Service `backend` ได้โดยตรงผ่าน Internal DNS ของ Docker (หากใช้ `localhost` ภายใน Container ของ PHP จะหมายถึงตัว Container ของ PHP เอง ไม่ใช่ Backend)

---

## คู่มืออ่านโค้ดฉบับย่อ (Code Walkthrough)

* **`backend/src/main.py`:** บริการ REST API ด้วย Python FastAPI มี 3 เส้นทางหลัก คือ `/` (หน้าข้อมูลพื้นฐาน), `/healthz` (ตรวจสอบสถานะความพร้อมของระบบ), และ `/api/v1/hello/{name}` (ตอบกลับข้อความทักทายในรูปแบบ JSON) พร้อมตั้งค่า `CORSMiddleware` เพื่ออนุญาตการเรียกใช้งานข้ามโดเมนและใช้ `Pydantic BaseModel` กำหนดโครงสร้างข้อมูลตอบกลับ
* **`backend/tests/test_main.py`:** ชุดทดสอบอัตโนมัติด้วย `pytest` ร่วมกับ `FastAPI TestClient` ซึ่งจำลองการส่งคำขอ HTTP เข้าสู่แอปพลิเคชันได้โดยไม่ต้องเปิดเซิร์ฟเวอร์จริง (ต้องติดตั้งไลบรารี `httpx` ใน `requirements.txt` เพื่อรองรับการทำงานของ `TestClient`)
* **`backend/Dockerfile`:** นิยามการสร้าง Container สำหรับ Backend โดยตั้งค่า `PYTHONDONTWRITEBYTECODE=1` และ `PYTHONUNBUFFERED=1` เพื่อให้แสดง Log ทันที, สร้างผู้ใช้แบบไม่ใช่ root (`appuser`) เพื่อความปลอดภัย, และกำหนด `HEALTHCHECK` ด้วย `urllib.request` เพื่อให้ Docker ตรวจสอบความพร้อมของ `/healthz` ก่อนให้ Frontend เริ่มทำงาน
* **`frontend/src/index.php`:** หน้าเว็บ PHP ที่อ่านค่าตัวแปรสภาพแวดล้อม `BACKEND_URL` แล้วใช้คำสั่ง `curl_init` และ `curl_exec` ยิงคำขอจากฝั่งเซิร์ฟเวอร์ไปยัง Backend เพื่อตรวจสอบสถานะและส่งชื่อไปทักทาย
* **`frontend/Dockerfile`:** ใช้ Image `php:8.2-apache`, เปิดโมดูล `rewrite` (`a2enmod rewrite`), กำหนดสิทธิ์เจ้าของไฟล์ให้ `www-data`, และเปิดรับการเชื่อมต่อที่พอร์ต `80`
* **`.dockerignore`:** ระบุไฟล์และโฟลเดอร์ที่ไม่ต้องคัดลอกเข้าสู่ Docker Image (เช่น `.venv/`, `__pycache__`, `.git`) เพื่อให้ขนาด Image เล็กและปลอดภัย

---

## วิธีการทดสอบรันในเครื่อง (Local Development บน Windows)

### 1. วิธีที่สะดวกที่สุด: รันด้วย Docker Compose (แนะนำ)
เปิด Windows Terminal (PowerShell) ในโฟลเดอร์ `sample-app/`:
```powershell
# สั่ง build และ start คอนเทนเนอร์ทั้งหมด
docker compose up -d --build

# ตรวจสอบสถานะการทำงาน
docker compose ps
```

* **เปิดเข้าใช้งานผ่านเบราว์เซอร์:**
  * **Frontend Web UI (PHP):** [http://localhost:8000](http://localhost:8000) (หน้าบ้านทดสอบยิง Request ข้ามคอนเทนเนอร์)
  * **Backend REST API (FastAPI):** [http://localhost:8080](http://localhost:8080)
  * **API Interactive Swagger Docs:** [http://localhost:8080/docs](http://localhost:8080/docs)

* **ดู Log และการหยุดทำงาน:**
  ```powershell
  # ดู Log รวม
  docker compose logs -f

  # ดูเฉพาะ Frontend หรือ Backend
  docker compose logs -f frontend
  docker compose logs -f backend

  # สั่งหยุดคอนเทนเนอร์
  docker compose down
  ```

---

### 2. การรัน Unit Test แยกส่วนในเครื่อง
* **ทดสอบ Backend (Python):**
  ```powershell
  cd backend
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  pytest tests/ -v
  ```
* **ทดสอบ Frontend (PHP) ผ่าน Docker:**
  ```powershell
  docker run --rm -v ${PWD}/frontend:/app -w /app php:8.2-cli php tests/test_syntax.php
  ```

---

## CI/CD Pipeline
* **Continuous Integration (`.github/workflows/ci.yml`):**
  1. `test-backend`: รัน Flake8 Lint และ Pytest สำหรับ Python Backend (ใช้ `working-directory: backend`)
  2. `test-frontend`: รัน PHP Syntax Check และ Lint สำหรับ PHP Frontend (ใช้ `working-directory: frontend`)
  3. `build-containers`: รัน Docker Build แบบ Matrix ขนานกันทั้ง 2 Image
* **Continuous Deployment (`.github/workflows/cd.yml.example`):**
  * เก็บไว้เป็นไฟล์ต้นแบบเพื่อป้องกันไม่ให้ Pipeline แสดงสถานะล้มเหลวในช่วงสัปดาห์ที่ 6-7 ที่ยังไม่ได้ตั้งค่า Google Cloud Secrets เมื่อถึงสัปดาห์ที่ 9 จึงเปลี่ยนชื่อไฟล์เป็น `cd.yml` เพื่อเปิดใช้งานจริง
