---
marp: true
theme: default
paginate: true
header: "03659331-66: Multi-Container with Docker Compose"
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
# 03659331-66: Multi-Container with Docker Compose
### การประสานงานหลายคอนเทนเนอร์ Networking และ Volumes
**สัปดาห์ที่ 05**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: YAML 101 และอุปมาเครือข่าย/พื้นที่จัดเก็บ
2. ความท้าทายของระบบ Multi-Tier Applications และ Docker Compose
3. โครงสร้างไฟล์ `docker-compose.yml`
4. Container Networking & DNS ภายใน
5. Data Persistence ด้วย Docker Volumes
6. Healthchecks และการจัดการ Environment Variables อย่างปลอดภัย
---

## พื้นฐาน YAML (3 กฎเหล็กก่อนเขียน Compose)
1. **ใช้ Space เท่านั้น ห้ามใช้ Tab:** การเยื้องหน้า (2 ช่องว่าง) คือตัวกำหนดลำดับชั้นแทนวงเล็บ
2. **คู่ข้อมูล (`key: value`):** ต้องมีช่องว่างหลังเครื่องหมาย `:` เสมอ
3. **รายการ (List):** ขึ้นต้นด้วยเครื่องหมาย `- ` และควรใส่เครื่องหมายคำพูดให้พอร์ต เช่น `- "8080:8000"`

```yaml
services:          # ระดับที่ 1 (Key หลัก)
  api:             # ระดับที่ 2 (เยื้อง 2 ช่องว่าง)
    ports:         # ระดับที่ 3 (เยื้อง 4 ช่องว่าง)
      - "8080:8000" # รายการ (List)
```
---

## ทำไมต้องมี Docker Compose?
* ในชีวิตจริง ระบบเว็บไม่ได้มีแค่ไฟล์โค้ดชิ้นเดียว:
  - Frontend Web UI (React / Vue)
  - Backend API (FastAPI / Node.js)
  - Database (PostgreSQL / MySQL)
  - In-Memory Cache (Redis)
* ถ้ารันด้วย `docker run` ปกติต้องพิมพ์คำสั่งยาวหลายบรรทัด เชื่อมเน็ตเวิร์กเอง
* **Docker Compose:** ช่วยนิยามทั้งระบบไว้ในไฟล์เดียว และสั่งรันทุกอย่างด้วยคำสั่งเดียว:
  ```bash
  docker compose up -d
  ```
---

## โครงสร้าง `docker-compose.yml`
```yaml
version: '3.8'

services:
  database:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: devuser
      POSTGRES_PASSWORD: secretpassword
      POSTGRES_DB: appdb
    volumes:
      - pgdata:/var/lib/postgresql/data

  api:
    build: .
    ports:
      - "8080:8080"
    environment:
      DB_HOST: database # เรียกหาผ่านชื่อ service ได้ทันที!
    depends_on:
      - database

volumes:
  pgdata:
```
---

## Container Networking ใน Docker Compose
* **อุปมา: อาคารสำนักงานที่มีเบอร์โทรศัพท์ภายใน**
  - `api` คือ **ฝ่ายต้อนรับ** ที่เปิดประตูออกถนนใหญ่ (`ports: "8080:8000"`)
  - `database` คือ **ห้องเอกสารลับ** ไม่ต้องเปิดประตูออกภายนอก แต่คุยกันภายในผ่านชื่อแผนกได้
* Docker Compose สร้าง **Bridge Network** พร้อม **Built-in DNS Server** ให้อัตโนมัติ
  - ไม่ต้องอ้าง IP Address (เช่น `172.18.0.3`) เพราะ IP เปลี่ยนได้ตลอด
  - Service `api` สามารถเชื่อมต่อ Database ผ่าน Hostname `database:5432` ได้ทันที
---

## Volumes: การเก็บรักษาข้อมูล (Data Persistence)
* **อุปมา: ไวท์บอร์ด vs ตู้เซฟ vs หน้าต่าง**
  - **Container ปกติ (Ephemeral):** เหมือน **ไวท์บอร์ดที่ถูกลบทุกเย็น** หยุดหรือลบทิ้งข้อมูลข้างในหายหมด
  - **Named Volumes (เหมาะกับ DB):** เหมือน **ตู้เซฟที่ Docker ดูแลให้** (`pgdata:/var/lib/postgresql/data`)
  - **Bind Mounts (เหมาะกับ Dev):** เหมือน **หน้าต่างเชื่อมโฟลเดอร์บนเครื่องตนเอง** (`./src:/app/src`) แก้โค้ดแล้วอัปเดตทันที
---

## Healthchecks และ Environment Variables อย่างปลอดภัย
* **ปัญหา Race Condition:** API มักเริ่มทำงานเร็วกว่า Database ทำให้เชื่อมต่อไม่ติด (Crash-loop)
* **ทางแก้:** กำหนด `healthcheck` ให้ฐานข้อมูล (เช่น `pg_isready`) และใช้ `depends_on` แบบ `condition: service_healthy`
* **การจัดการความลับ (`.env`):**
  - ไม่เขียนรหัสผ่านตรงๆ ใน `docker-compose.yml` แต่เรียกผ่าน `${DB_PASSWORD}`
  - เก็บค่าจริงไว้ในไฟล์ `.env` และเพิ่ม `.env` ลงใน `.gitignore` เพื่อไม่ให้หลุดขึ้น GitHub