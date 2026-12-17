# Lab 04: Containerization Essentials with Docker (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจโครงสร้างและการทำงานของ Container บนระบบปฏิบัติการ Windows ผ่าน Docker Desktop (WSL 2 Backend)
2. เขียน `Dockerfile` เพื่อบรรจุ Web API (FastAPI) ลงใน Linux Container Image ได้อย่างถูกต้อง
3. สั่ง Build, Run, จัดการ Port Forwarding, ดู Logs, และทดสอบเรียก API ผ่าน PowerShell
4. เข้าใจและป้องกันปัญหา Line Endings (CRLF vs LF) ระหว่างไฟล์บน Windows กับคอนเทนเนอร์

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: สร้างโฟลเดอร์ทำงานในเครื่องของตนเอง (Local Scratch Workspace)**
* **คำชี้แจง:** แล็บนี้มุ่งเน้นการเรียนรู้การเขียนคำสั่งใน `Dockerfile` จากศูนย์ นิสิตสร้างโฟลเดอร์ `docker-lab/` ขึ้นใหม่ในเครื่อง และเขียนไฟล์สั้นๆ (`app.py`, `requirements.txt`, `Dockerfile`, `.dockerignore`) ด้วยตนเอง เพื่อทำความเข้าใจลำดับชั้นของ Docker Image Layer และการ Cache ได้อย่างลึกซึ้งที่สุด

---

## ขั้นตอนการปฏิบัติการ

> [!IMPORTANT]
> **ข้อควรระวังสำคัญสำหรับผู้ใช้ Windows:**
> 1. ตรวจสอบว่าโปรแกรม **Docker Desktop** กำลังเปิดทำงานอยู่เสมอ (ไอคอนปลาวาฬที่มุมขวาล่างของ Taskbar ต้องเป็นสีเขียว `Engine running`)
> 2. **ตรวจสอบ Line Endings ใน VS Code:** ดูแถบสถานะมุมล่างขวาของหน้าต่าง VS Code หากระบุว่า **CRLF** ให้คลิกแล้วเปลี่ยนเป็น **LF** เพื่อป้องกันปัญหาตัวอักษรแฝง `\r` ในคอนเทนเนอร์

### พื้นฐานที่ควรรู้ก่อนเริ่ม (10 นาที)
* **`FastAPI` และ `uvicorn` คืออะไร:** ในแล็บนี้เราใช้ `FastAPI` (เฟรมเวิร์ก Python สำหรับสร้าง Web API ที่ตอบกลับข้อมูลเป็น JSON) รันคู่กับ `uvicorn` (ตัวเว็บเซิร์ฟเวอร์ที่คอยรับคำขอ HTTP คล้ายกับบทบาทของ Apache ในฝั่ง PHP)
* **ทำไมต้องระบุ `--host 0.0.0.0`:** เพื่อให้เว็บเซิร์ฟเวอร์ภายใน Container เปิดรับการเชื่อมต่อที่ส่งเข้ามาจากเครื่อง Windows ภายนอกได้
* **ทำความเข้าใจ Port Mapping (`-p 8000:8080`):** รูปแบบคือ `-p <พอร์ตเครื่องเรา>:<พอร์ตในContainer>` ตัวอย่างนี้หมายถึงการเปิดประตูพอร์ต `8000` บนเครื่อง Windows เพื่อส่งต่อไปยังพอร์ต `8080` ของโปรแกรมภายใน Container (ทำให้เราเรียกทดสอบผ่าน `http://localhost:8000/` ได้)

---

### 1. โครงสร้างไฟล์สำหรับ Lab นี้
เปิด Windows Terminal (PowerShell) แล้วสร้างโฟลเดอร์ทำงาน:
```powershell
mkdir docker-lab
cd docker-lab
code .
```

สร้างโครงสร้างไฟล์ภายในโปรเจกต์ดังนี้:
```text
docker-lab/
├── app.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

#### ไฟล์ `requirements.txt`:
```text
fastapi>=0.110.0
uvicorn[standard]>=0.28.0
```

#### ไฟล์ `app.py`:
```python
from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "online",
        "container_id": os.getenv("HOSTNAME", "unknown"),
        "message": "Hello from inside the Docker Container on Windows!"
    }

@app.get("/health")
def health_check():
    return {"health": "ok"}
```

#### ไฟล์ `.dockerignore`:
ป้องกันไฟล์ขยะของ Windows ไม่ให้หลุดเข้าไปเปลืองเนื้อที่ใน Image:
```text
__pycache__
*.pyc
*.pyo
*.pyd
.env
.git
.vscode
Thumbs.db
Desktop.ini
```

---

### 2. เขียน `Dockerfile`
สร้างไฟล์ `Dockerfile` (ต้องไม่มีนามสกุลไฟล์) เพื่อระบุขั้นตอนการประกอบ Image:
```dockerfile
# 1. ใช้ Base Image ขนาดเล็กที่สร้างบน Linux Debian
FROM python:3.11-slim

# 2. กำหนด Working Directory ภายในคอนเทนเนอร์
WORKDIR /app

# 3. คัดลอกและติดตั้ง Dependencies ก่อนเพื่อใช้ประโยชน์จาก Docker Layer Cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. คัดลอกโค้ดโปรแกรมเข้าสู่คอนเทนเนอร์
COPY app.py .

# 5. ประกาศ Port ที่คอนเทนเนอร์พร้อมให้บริการ
EXPOSE 8080

# 6. คำสั่งรัน Server เมื่อคอนเทนเนอร์สตาร์ต
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

### 3. Build & Run Docker Container ผ่าน PowerShell

เปิดแท็บ PowerShell ใน Windows Terminal หรือใน VS Code (`Ctrl + ~`) แล้วรันคำสั่ง:

#### 1. สั่ง Build Container Image:
```powershell
docker build -t my-first-api:v1 .
```
*(หากเป็นการรันครั้งแรก ระบบจะดาวน์โหลด Base Image `python:3.11-slim` มาเก็บไว้)*

#### 2. ตรวจสอบว่า Image ถูกสร้างสำเร็จ:
```powershell
docker images
```
* สังเกตขนาดของ Image ควรอยู่ที่ไม่เกิน 150-180 MB

#### 3. สั่งรัน Container:
แมปพอร์ต `8000` จากเครื่อง Windows (Host Port) เข้าไปยังพอร์ต `8080` ภายในคอนเทนเนอร์ (Container Port) และสั่งให้ทำงานเบื้องหลัง (`-d`):
```powershell
docker run -d -p 8000:8080 --name my-running-api my-first-api:v1
```

#### 4. ทดสอบเรียกใช้งาน API บน Windows:
> [!NOTE]
> บน Windows PowerShell คำสั่ง `curl` แบบย่ออาจเป็น alias ของ `Invoke-WebRequest` ใน PowerShell 5.1 ดังนั้นขอแนะนำ 3 วิธีนี้ (เรียกผ่านพอร์ต `8000` ที่เราแมปไว้บนเครื่อง Windows):

```powershell
# วิธีที่ 1: ใช้ curl.exe ของระบบ Windows (ได้ JSON สวยงาม)
curl.exe http://localhost:8000/

# วิธีที่ 2: ใช้คำสั่ง PowerShell ดั้งเดิม
Invoke-RestMethod http://localhost:8000/

# วิธีที่ 3: เปิดผ่านเบราว์เซอร์ (Edge / Chrome)
Start-Process http://localhost:8000/
```
* **ผลลัพธ์ที่ได้รับ:**
  ```json
  {"status":"online","container_id":"a1b2c3d4e5f6","message":"Hello from inside the Docker Container on Windows!"}
  ```

#### 5. ดู Log ภายใน Container แบบ Real-time:
```powershell
docker logs -f my-running-api
# กด Ctrl + C เพื่อออกจากหน้าจอ logs
```

#### 6. ทดลองเข้าไปรันคำสั่งภายในคอนเทนเนอร์ (Interactive Shell):
```powershell
docker exec -it my-running-api sh
# เมื่อเข้ามาอยู่ในคอนเทนเนอร์ ลองพิมพ์:
uname -a
ls -la
exit
```

#### 7. การสั่งหยุดและลบ Container:
```powershell
# หยุดคอนเทนเนอร์
docker stop my-running-api

# ลบคอนเทนเนอร์ออก
docker rm my-running-api
```

---

## เคล็ดลับเพิ่มเติมสำหรับผู้ใช้ Windows: Live Code Reloading ด้วย Volume Mounting
หากต้องการแก้ไขโค้ด `app.py` บน Windows แล้วให้ผลลัพธ์ในคอนเทนเนอร์เปลี่ยนทันทีโดยไม่ต้อง Build Image ใหม่ทุกครั้ง:
```powershell
docker run -d -p 8000:8080 -v ${PWD}:/app --name my-dev-api my-first-api:v1 uvicorn app:app --host 0.0.0.0 --port 8080 --reload
```
*(ใน PowerShell ตัวแปร `${PWD}` จะแทนที่โฟลเดอร์ปัจจุบันบนเครื่อง Windows ให้โดยอัตโนมัติ)*

---

## งานที่ต้องส่ง (Submission)
1. ส่งไฟล์ `Dockerfile` ที่เขียนขึ้น
2. ถ่ายภาพหน้าจอ Windows Terminal (PowerShell) แสดงผลลัพธ์ของคำสั่ง:
   * `docker ps` (แสดงคอนเทนเนอร์กำลังรัน)
   * `curl.exe http://localhost:8000/` หรือ `Invoke-RestMethod http://localhost:8000/`
