---
marp: true
theme: default
paginate: true
header: "03659331-66: Containerization with Docker"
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
# 03659331-66: Containerization with Docker
### พื้นฐาน Container เทคโนโลยี Docker และการเขียน Dockerfile
**สัปดาห์ที่ 04**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ปัญหา "It works on my machine!"
2. สถาปัตยกรรม: Virtual Machine vs Container
3. เทคโนโลยีเบื้องหลังของ Linux (Namespaces & Cgroups)
4. Docker Components & Architecture
5. โครงสร้างคำสั่งใน `Dockerfile`
6. การจัดการ Container Lifecycle (Build, Run, Inspect, Exec)
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที): OS, Process และ Port
* **OS Kernel & Process:** Kernel คือผู้ดูแลทรัพยากรเครื่อง ส่วน Process คือโปรแกรมที่กำลังเปิดทำงานอยู่
* **Localhost & Port:** `localhost` คือเครื่องของเราเอง ส่วน `Port` คือหมายเลขประตูบริการของแต่ละโปรแกรม
* **ทำไมต้อง `--host 0.0.0.0`:** เพื่อให้เว็บเซิร์ฟเวอร์ใน Container เปิดรับการเชื่อมต่อจากภายนอกได้
* **Port Mapping (`-p 8000:8080`):**
  - ฝั่งซ้าย (`8000`) = พอร์ตบนเครื่อง Windows ของเรา (Host Port)
  - ฝั่งขวา (`8080`) = พอร์ตของโปรแกรมภายใน Container (Container Port)
---

## อุปมาหลักของ Docker ที่ควรจำ
* **VM vs Container:**
  - **VM** = บ้านเดี่ยว (มีระบบน้ำ-ไฟ-ที่ดินแยกของแต่ละหลัง)
  - **Container** = ห้องชุดในคอนโด (ใช้โครงสร้างตึก/Kernel ร่วมกัน แต่แยกห้องอิสระ)
* **Dockerfile vs Image vs Container:**
  - **Dockerfile** = สูตรอาหาร (รายการขั้นตอนการสร้าง)
  - **Docker Image** = กล่องอาหารแช่แข็งสำเร็จรูป (Read-only, ส่งต่อได้)
  - **Docker Container** = อาหารที่อุ่นเสิร์ฟบนโต๊ะจริง (กำลังรันอยู่ สร้างหลายกล่องพร้อมกันได้)
---

## ปัญหาโลกแตก: "บนเครื่องผมก็รันได้นะ!"
* เครื่อง Dev ใช้ macOS, เครื่อง Tester ใช้ Windows, เซิร์ฟเวอร์ใช้ Ubuntu
* ปัญหาความแตกต่างของ:
  - OS-level packages
  - ภาษา/รันไทม์เวอร์ชัน (Node 16 vs Node 20, Python 3.8 vs 3.11)
  - Path, Environment variables, Dependencies
* **โซลูชัน:** แพ็กโค้ด + รันไทม์ + ทุกอย่างที่ต้องใช้ มัดรวมกันเป็น **Container**
---

## Virtual Machine vs Container
```text
+-----------------------+        +-----------------------+
|  App A   |   App B    |        |  App A   |   App B    |
| Libraries/Dependencies|        | Libraries/Dependencies|
|    Guest OS (GBs)     |        +-----------------------+
+-----------------------+        |     Docker Engine     |
|   Hypervisor (VMware) |        +-----------------------+
+-----------------------+        |  Host OS (Linux Kernel|
|    Host Hardware      |        |     Host Hardware     |
+-----------------------+        +-----------------------+
       Virtual Machine                    Container
```
* Container ไม่ต้องจำลอง OS ซ้ำ ใช้ Kernel ร่วมกัน -> ขนาดเบากว่า สตาร์ตในระดับวินาที!
---

## [ความรู้เสริม / Conceptual] เบื้องหลัง Linux: Namespaces & Cgroups
* **Linux Namespaces (มุมมองสิ่งที่เห็น):**
  - **PID:** ทำให้แอปใน Container เห็นตัวเองเป็น PID 1
  - **NET:** มี IP และ Port แยกอิสระจากเครื่อง Host
  - **MNT:** มองเห็นเฉพาะ Root File System ของ Container ตัวเอง
* **Control Groups / cgroups (ทรัพยากรที่ใช้ได้):**
  - จำกัด CPU คอร์ เช่น `--cpus="1.5"`
  - จำกัด RAM เช่น `--memory="512m"` (เกินกว่านี้โดน OOMKilled)
---

## คำสั่งสำคัญใน Dockerfile
```dockerfile
# 1. ฐานรากของระบบ
FROM python:3.11-slim

# 2. กำหนดไดเรกทอรีทำงาน
WORKDIR /app

# 3. ก็อปปี้ไฟล์และติดตั้งไลบรารี
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. ก็อปปี้โค้ดของแอปพลิเคชัน
COPY src/ ./src/

# 5. เปิดพอร์ตและกำหนดคำสั่งเริ่มต้น
EXPOSE 8080
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
```
---

## Docker CLI Cheatsheet
```bash
# การสร้าง Image
docker build -t my-app:v1 .

# การรัน Container (จับคู่พอร์ต 8000 ของเครื่องเรา เข้าพอร์ต 8080 ของ Container)
docker run -d -p 8000:8080 --name app-container my-app:v1

# การตรวจสอบ
docker ps           # ดูคอนเทนเนอร์ที่กำลังรัน
docker logs -f app  # ดู log แบบเรียลไทม์
docker exec -it app sh # มุดเข้าไปข้างในคอนเทนเนอร์

# การหยุดและลบ
docker stop app-container
docker rm app-container
```
---

## Dockerfile Best Practices
1. **ใช้ Base Image ที่เจาะจงและขนาดเล็ก:** ใช้ `-slim` หรือ `-alpine` แทน `:latest`
2. **ใช้ `.dockerignore`:** ไม่ก็อปปี้ `node_modules`, `.git`, `.env` เข้า Image
3. **จัดเรียง Layer Cache:** เอาสิ่งที่เปลี่ยนน้อยไว้บน (`requirements.txt`) เอาสิ่งที่เปลี่ยนบ่อยไว้ล่าง (`src/`)
4. **ความปลอดภัย:** รันด้วย Non-root User เสมอเพื่อป้องกันสิทธิ์หลุด