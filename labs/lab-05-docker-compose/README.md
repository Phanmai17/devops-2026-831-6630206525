# Lab 05: Multi-Container Orchestration with Docker Compose (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. สามารถเขียนไฟล์ `docker-compose.yml` เพื่อจัดการ Service หลายตัว (Web API + PostgreSQL) บน Windows
2. เข้าใจการทำงานของ Container Networking และการส่งผ่าน Environment Variables ภายใน Network เดียวกัน
3. จัดการ Data Persistence ผ่าน Docker Named Volumes เพื่อไม่ให้ข้อมูลสูญหายเมื่อหยุด Container บน Docker Desktop
4. ควบคุมวงจรชีวิตของระบบ (Lifecycle) ผ่านคำสั่ง `docker compose` ใน PowerShell

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: ต่อยอดระบบ Multi-Container ในเครื่อง (Local Multi-Container Workspace)**
* **คำชี้แจง:** แล็บนี้เป็นการต่อยอดจากการรัน Single Container ใน Lab 04 สู่การประสานงานหลายคอนเทนเนอร์ (Web API + PostgreSQL) นิสิตสร้างโฟลเดอร์ `compose-lab/` ในเครื่องเพื่อฝึกเขียนไฟล์ `docker-compose.yml` และทำความเข้าใจกลไก Container Networking กับ Volume Persistence ด้วยตนเอง

---

## ขั้นตอนการปฏิบัติการ

> [!TIP]
> บน Windows ให้ใช้คำสั่ง `docker compose` (มีวรรค - Docker Compose V2 ที่มาพร้อมกับ Docker Desktop) แทนคำสั่งแบบเก่า `docker-compose` (มีขีดกลาง)

---

### 1. โครงสร้างไฟล์
สร้างโฟลเดอร์สำหรับทำแล็บและเปิดใน VS Code:
```powershell
mkdir compose-lab
cd compose-lab
code .
```

สร้างไฟล์ `docker-compose.yml` ในโฟลเดอร์โปรเจกต์:
```yaml
version: '3.8'

services:
  database:
    image: postgres:15-alpine
    container_name: devops-postgres
    restart: always
    environment:
      POSTGRES_USER: devops_user
      POSTGRES_PASSWORD: secretpassword
      POSTGRES_DB: devops_db
    # หมายเหตุด้านความปลอดภัย: ในระบบ Production ไม่ควรเปิดพอร์ต 5432 ออกสู่เครื่องโฮสต์
    # เพื่อให้ติดต่อได้เฉพาะบริการภายใน app-network เท่านั้น
    # (หากต้องการเชื่อมจากโปรแกรมภายนอก เช่น DBeaver หรือ pgAdmin ในเครื่องตนเอง จึงค่อยเปิดบรรทัดด้านล่าง)
    # ports:
    #   - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U devops_user -d devops_db"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks:
      - app-network

  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: devops-api
    restart: on-failure
    depends_on:
      database:
        condition: service_healthy
    environment:
      DATABASE_HOST: database
      DATABASE_PORT: 5432
      DATABASE_USER: devops_user
      DATABASE_PASSWORD: secretpassword
      DATABASE_NAME: devops_db
    ports:
      - "8080:8080"
    networks:
      - app-network

volumes:
  postgres_data:
    driver: local

networks:
  app-network:
    driver: bridge
```

---

### 2. เขียนโค้ด API เชื่อมต่อกับฐานข้อมูล PostgreSQL

> [!NOTE]
> **การส่งผ่านค่า Environment Variables:** ค่าที่นิสิตกำหนดในส่วน `environment:` ของ `docker-compose.yml` (เช่น `DATABASE_HOST: database`) จะถูกส่งเข้าไปใน Container ของ `api` และโค้ด `app.py` จะอ่านค่านั้นมาใช้งานผ่านคำสั่ง `os.getenv("DATABASE_HOST", "localhost")` โดยเหตุผลที่ใช้ชื่อ `database` แทน `localhost` เป็นเพราะภายใน Docker Network คอนเทนเนอร์เรียกหากันผ่านชื่อ Service (Internal DNS)

สร้างไฟล์ `requirements.txt`:
```text
fastapi>=0.110.0
uvicorn[standard]>=0.28.0
psycopg2-binary>=2.9.9
```

สร้างไฟล์ `app.py`:
```python
from fastapi import FastAPI, HTTPException
import psycopg2
import os

app = FastAPI()

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DATABASE_HOST", "localhost"),
            port=os.getenv("DATABASE_PORT", "5432"),
            user=os.getenv("DATABASE_USER", "devops_user"),
            password=os.getenv("DATABASE_PASSWORD", "secretpassword"),
            dbname=os.getenv("DATABASE_NAME", "devops_db")
        )
        return conn
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

@app.get("/")
def read_root():
    return {"message": "Multi-container app is running on Windows!"}

@app.get("/db-check")
def check_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT version();")
    db_version = cur.fetchone()
    cur.close()
    conn.close()
    return {
        "status": "connected",
        "database_version": db_version[0]
    }
```

และใช้ `Dockerfile` แบบเดียวกับใน Lab 04:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 8080
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

### 3. คำสั่งควบคุม Docker Compose ผ่าน Windows PowerShell

#### 1. สั่งรันทุก Service ในโหมด Background (`-d`) พร้อมสั่ง Build Image ใหม่:
```powershell
docker compose up -d --build
```
* Docker จะสร้าง Network ชื่อ `compose-lab_app-network` และ Volume ชื่อ `compose-lab_postgres_data` ให้อัตโนมัติ

#### 2. ตรวจสอบสถานะของ Container ทั้งหมด:
```powershell
docker compose ps
```
* ทั้ง `devops-api` และ `devops-postgres` ต้องขึ้นสถานะ `Up` (หรือ `running`)

#### 3. ดู Logs รวม หรือดูเฉพาะ service:
```powershell
# ดู logs ทั้งหมด
docker compose logs -f

# หรือดูเฉพาะ Service api
docker compose logs -f api
```

#### 4. ทดสอบเรียก API เชื่อมต่อฐานข้อมูลจาก PowerShell:
```powershell
# ทดสอบเรียก endpoint ตรวจสอบฐานข้อมูล
Invoke-RestMethod http://localhost:8080/db-check

# หรือใช้ curl.exe
curl.exe http://localhost:8080/db-check
```
* **ผลลัพธ์ที่ถูกต้อง:** ได้รับ JSON ระบุเวอร์ชันของ PostgreSQL 15 กลับมาอย่างสมบูรณ์

#### 5. ทดสอบเข้าไปรันคำสั่ง SQL ภายใน Container Database:
```powershell
docker compose exec database psql -U devops_user -d devops_db -c "SELECT current_database(), current_user;"
```

#### 6. การหยุดและลบ Container:
```powershell
# 1. หยุดและลบคอนเทนเนอร์ (ข้อมูลใน volume ยังคงปลอดภัย)
docker compose down

# 2. กรณีต้องการล้างข้อมูลใน Volume ทั้งหมดออกด้วย (ระวัง: ข้อมูลจะหายทั้งหมด)
docker compose down -v
```

---

## งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Windows Terminal แสดงผลลัพธ์:
1. `docker compose ps` แสดง Service ทั้ง `api` และ `database` รันสถานะ `Up`
2. ผลลัพธ์ของการเรียก `Invoke-RestMethod http://localhost:8080/db-check` ที่ได้ข้อความตอบกลับจากฐานข้อมูลสำเร็จ
