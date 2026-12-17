# Week 05: Multi-Container Orchestration with Docker Compose

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจสถาปัตยกรรม Multi-Tier System:** การประกอบร่างระหว่าง Web/API, Database (PostgreSQL) และ In-memory Cache (Redis)
2. **เข้าใจกลไก Docker Networking & Service Discovery:** การทำงานของ Internal DNS ภายใน User-Defined Bridge Network
3. **วิเคราะห์ความแตกต่างของ Storage Persistence:** ระหว่าง Named Volumes (สำหรับ Database) และ Bind Mounts (สำหรับ Live Code Reload)
4. **จัดการลำดับการสตาร์ตระบบด้วย Healthchecks & `depends_on` condition**
5. **เขียนและจัดการไฟล์ `docker-compose.yml` ระดับมาตรฐานอุตสาหกรรม** พร้อมบริหาร Environment Variables ได้อย่างปลอดภัย

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)

### 1. พื้นฐานไวยากรณ์ YAML (YAML 101)
ไฟล์ `docker-compose.yml` เขียนด้วยรูปแบบ **YAML** ซึ่งอาศัยการเยื้องหน้า (Indentation) แทนการใช้วงเล็บปีกกาเหมือน JSON โดยมีกฎสำคัญ 3 ข้อ ดังนี้:
1. **ใช้ช่องว่าง (Space) เท่านั้น ห้ามใช้ปุ่ม Tab:** โดยทั่วไปนิยมใช้ 2 ช่องว่างต่อ 1 ระดับ หากเยื้องหน้าไม่ตรงกันแม้แต่ 1 ช่องว่างคำสั่งจะไม่สามารถอ่านไฟล์ได้
2. **คู่ข้อมูล (Key-Value):** เขียนในรูป `key: value` โดยต้องมีช่องว่างหลังเครื่องหมายโคลอน (`:`) เสมอ
3. **รายการ (List):** ใช้เครื่องหมายขีดกลางตามด้วยช่องว่าง (`- `) เช่น รายการพอร์ตควรใส่เครื่องหมายคำพูดกำกับ (`- "8080:8000"`) เพื่อป้องกันการตีความผิดพลาด

### 2. อุปมาเปรียบเทียบเพื่อให้เห็นภาพระบบ
* **Docker Network และ Internal DNS เปรียบเสมือน "อาคารสำนักงานที่มีเบอร์โทรศัพท์ภายใน":**
  * บริการ `api` เปรียบเสมือน **ฝ่ายต้อนรับ** ที่เปิดประตูออกถนนใหญ่ (`ports: "8080:8000"`) ให้ผู้ใช้ภายนอกติดต่อเข้ามาได้
  * บริการ `database` เปรียบเสมือน **ห้องเก็บเอกสารลับ** ที่ไม่ต้องเปิดประตูออกสู่ถนนใหญ่ (ไม่จำเป็นต้องเปิด Port สู่ Host) แต่ฝ่ายต้อนรับสามารถต่อสายภายในหาชื่อแผนก `database` ได้โดยตรงโดยไม่ต้องจำเลข IP ที่อาจเปลี่ยนไปทุกครั้งที่เริ่มระบบใหม่
* **Storage Persistence เปรียบเสมือน "ไวท์บอร์ด ตู้เซฟ และหน้าต่าง":**
  * **Container ปกติ (Ephemeral):** เหมือน **กระดานไวท์บอร์ดที่ถูกลบทุกเย็นเมื่อปิดร้าน** หากลบ Container ข้อมูลที่เขียนไว้ด้านในจะหายไปทั้งหมด
  * **Named Volume:** เหมือน **ตู้เซฟที่ Docker จัดการดูแลให้** แม้จะเปลี่ยนหรือลบ Container ใหม่ ข้อมูลฐานข้อมูลในตู้เซฟยังคงปลอดภัย
  * **Bind Mount:** เหมือน **หน้าต่างกระจกใสเชื่อมกับโฟลเดอร์บนเครื่องของนิสิตโดยตรง** เมื่อแก้โค้ดใน VS Code บนเครื่อง ฝั่ง Container จะเห็นการเปลี่ยนแปลงทันที

### 3. การส่งผ่านค่า Environment Variables สู่โค้ดแอปพลิเคชัน
```text
  [ ไฟล์ .env / docker-compose.yml ] ──> [ ระบบปฏิบัติการภายใน Container ] ──> [ โค้ด Python: os.getenv("DATABASE_HOST") ]
```
เมื่อเรากำหนดค่า `environment:` ใน `docker-compose.yml` ตัว Docker จะส่งค่านั้นเข้าไปเป็นตัวแปรสภาพแวดล้อมของ Container ทำให้โค้ดแอปพลิเคชันดึงไปใช้งานได้โดยไม่ต้องเขียนรหัสผ่านหรือชื่อโฮสต์ฝังตายตัวในซอร์สโค้ด

---

## 2. Multi-Tier Architecture & Docker Networking

เมื่อแอปพลิเคชันมีความซับซ้อน เราไม่ควรยัดทุกอย่างลงใน Container เดียว (Single Container Anti-Pattern) แต่ควรแยกหน้าที่ตามหลัก **Single Responsibility Principle**:

```text
                               +-------------------------------------------------------+
                               |            Docker User-Defined Bridge Network         |
                               |                                                       |
  [ External Client / Browser ]|   +--------------------+     +---------------------+  |
               │               |   |   api-service      |     |     db-service      |  |
               │ :8080         |   | (FastAPI App)      | ──> | (PostgreSQL 16)     |  |
               └───────────────┼──>| Port 8080:8000     |     | Internal Port: 5432 |  |
                               |   +--------------------+     +---------------------+  |
                               |             │                           │             |
                               |             ▼                           ▼             |
                               |    [ Bind Mount: ./src ]       [ Named Volume: db_data]
                               +-------------------------------------------------------+
```

### กลไก Service Discovery & Embedded DNS:
* Docker Engine มี **Embedded DNS Server** อยู่ที่ IP `127.0.0.11`
* แต่ละ Service สามารถเรียกหากันด้วย **"ชื่อ Service (Service Name)"** ได้โดยตรง เช่น ในโค้ด FastAPI สามารถต่อ Database ได้ด้วย Hostname:
  ```python
  DATABASE_URL = "postgresql://user:pass@db-service:5432/appdb"
  ```
* **ความปลอดภัย:** Service ฐานข้อมูล (`db-service`) **ไม่ต้องเปิด Port สู่โลกภายนอก (Expose to Host)** แต่สามารถคุยกับ `api-service` ได้อย่างปลอดภัยภายในวง Network เดียวกัน

---

## 3. Data Persistence: Named Volumes vs Bind Mounts

Container โดยธรรมชาติเป็น **Stateless & Ephemeral** (ข้อมูลใน Container Layer จะหายไปทันทีเมื่อสั่งลบ Container) จึงต้องใช้ระบบ Mount ภายนอก:

```text
1. Bind Mount (ผูกกับ Path บน Host โดยตรง):
   Host Directory:  /Users/dev/my-project/src/  <═════>  Container: /app/src/
   • วัตถุประสงค์: เหมาะสำหรับ Local Development (เมื่อเราแก้โค้ดใน VS Code ฝั่ง Container จะ Hot-Reload ทันที)

2. Named Volume (ให้ Docker จัดการ Storage ให้ในพื้นที่เฉพาะ):
   Docker Managed Storage:  /var/lib/docker/volumes/db_data/  <═════>  Container: /var/lib/postgresql/data/
   • วัตถุประสงค์: เหมาะสำหรับ Production Database (ความเร็วสูง, ปลอดภัย, ข้อมูลไม่หายเมื่อสั่ง docker compose down)
```

---

## 4. การจัดการ Startup Dependency & Healthchecks

ปัญหาคลาสสิกของ Docker Compose คือ: **"API สตาร์ตเร็วกว่า Database ทำให้ API พัง (Crash-loop) เพราะต่อฐานข้อมูลไม่ติด"**

การใช้ `depends_on: [db]` แบบธรรมดาเพียงแค่รอให้ Container `db` เริ่มรัน แต่ **ไม่ได้รอให้ PostgreSQL พร้อมรับการเชื่อมต่อจริง**

### วิธีแก้ปัญหาด้วย Healthcheck & `service_healthy`:
```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: devops_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: secretpassword
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d devops_db"]
      interval: 5s
      timeout: 5s
      retries: 5

  api:
    build: .
    ports:
      - "8080:8000"
    depends_on:
      db:
        condition: service_healthy  #  รอจนกระทั่ง db ผ่าน Healthcheck ก่อนจึงจะเริ่มรัน api!
```

---

## 5. โครงสร้างไฟล์ `docker-compose.yml` สมบูรณ์

```yaml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: devops-fastapi-app
    restart: unless-stopped
    ports:
      - "8080:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:${DB_PASSWORD}@db:5432/devops_db
      - ENVIRONMENT=development
    volumes:
      - ./src:/app/src:ro  # Read-only bind mount สำหรับ hot-reload
    depends_on:
      db:
        condition: service_healthy
    networks:
      - app-network

  db:
    image: postgres:16-alpine
    container_name: devops-postgres-db
    restart: always
    environment:
      - POSTGRES_DB=devops_db
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks:
      - app-network

volumes:
  db_data:
    name: devops_postgres_data

networks:
  app-network:
    name: devops_internal_network
    driver: bridge
```

---

## 6. คำสั่ง Docker Compose ที่ใช้ในชีวิตจริง

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `docker compose up -d` | สตาร์ตทุก Services ในฉากหลัง (Detached Mode) |
| `docker compose up --build` | บังคับ Rebuild Image ใหม่ก่อนสตาร์ต (ใช้เมื่อแก้ Dockerfile) |
| `docker compose down -v` | หยุดและลบ Containers, Networks และ Volumes (`-v` ลบข้อมูลใน Volume ด้วย) |
| `docker compose logs -f api` | สตรีมดู Log แบบ Real-time เฉพาะของ Service `api` |
| `docker compose ps` | แสดงสถานะและ Health status ของทุก Containers ในระบบ |
| `docker compose exec api sh` | เปิด Interactive Shell เข้าไปใน Container ที่กำลังรันอยู่ |

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมเราจึงไม่ควรระบุ `ports: - "5432:5432"` ให้กับ Service ฐานข้อมูล หากมีเพียง Service ภายใน Network เดียวกันเท่านั้นที่ต้องเชื่อมต่อกับมัน?
2. อธิบายความแตกต่างระหว่างคำสั่ง `docker compose down` ธรรมดา กับ `docker compose down -v`?
3. หาก Service A และ Service B อยู่ในไฟล์ `docker-compose.yml` เดียวกัน แต่อยู่คนละ `networks` ที่ไม่มีจุดเชื่อมกัน ทั้งสอง Service จะสามารถสื่อสารกันผ่าน Service Name ได้หรือไม่?
