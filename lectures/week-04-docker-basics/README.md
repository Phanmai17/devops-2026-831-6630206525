# Week 04: Containerization Essentials & Docker Internals

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **อธิบายความแตกต่างเชิงสถาปัตยกรรม** ระหว่าง Virtual Machines (Hypervisor) และ Containers (Shared OS Kernel) ได้อย่างลึกซึ้ง
2. **เข้าใจกลไกเบื้องหลังของ Linux Kernel:** Namespaces (การแยกมุมมองของ Process) และ Control Groups (cgroups: การจำกัดทรัพยากร)
3. **เข้าใจโครงสร้างของ Docker Engine:** Docker CLI, dockerd Daemon, containerd, runc และ OCI Specifications
4. **วิเคราะห์ระบบจัดเก็บไฟล์แบบ Union File System (OverlayFS)** และกลไก Layer Caching
5. **เขียน Dockerfile ตามมาตรฐานระดับ Production:** การเลือก Base Image, Multi-stage Builds, การรันด้วย Non-root User และการลดขนาด Image

---

## 1.5 พื้นฐานที่ควรรู้ก่อนเริ่ม (15-20 นาที): ระบบปฏิบัติการ, Process, Port และอุปมาของ Docker

ก่อนเข้าสู่การทำงานของ Docker นิสิตควรทำความเข้าใจคำศัพท์พื้นฐานและอุปมาสำคัญดังต่อไปนี้:

1. **ระบบปฏิบัติการ (OS / Kernel) และ Process:**
   * **OS Kernel** คือแกนกลางของระบบปฏิบัติการที่ทำหน้าที่จัดสรร CPU หน่วยความจำ (RAM) และฮาร์ดดิสก์ให้กับโปรแกรมต่างๆ
   * **Process** คือโปรแกรมที่กำลังเปิดทำงานอยู่บนเครื่องคอมพิวเตอร์ในขณะนั้น
2. **เครือข่ายพื้นฐาน (`localhost`, `Port`, และ `0.0.0.0`):**
   * **`localhost` (หรือ `127.0.0.1`):** หมายถึงที่อยู่ของ "เครื่องคอมพิวเตอร์ของเราเอง"
   * **`Port`:** เปรียบเหมือน "หมายเลขประตูหรือช่องบริการ" ของแต่ละโปรแกรมในเครื่องเดียวกัน (เช่น เว็บเซิร์ฟเวอร์ใช้พอร์ต `8080`)
   * **`--host 0.0.0.0`:** เมื่อรันเว็บเซิร์ฟเวอร์ (เช่น `FastAPI` + `uvicorn`) ภายใน Container ต้องกำหนดให้รับการเชื่อมต่อที่ `0.0.0.0` เพื่อให้เปิดรับคำขอจากภายนอก Container ได้ (หากใช้ `127.0.0.1` จะเข้าถึงได้เฉพาะภายในตัว Container เองเท่านั้น)
   * **Port Mapping (`-p 8000:8080`):** เปรียบ Container เป็นห้องปิดทึบ ตัวเลขฝั่งซ้าย (`8000`) คือพอร์ตบนเครื่อง Windows ของเรา (Host Port) และตัวเลขฝั่งขวา (`8080`) คือพอร์ตของโปรแกรมภายใน Container (Container Port) คำสั่ง `-p 8000:8080` จึงหมายถึงการต่อท่อจากประตู 8000 บนเครื่องเราเข้าไปยังประตู 8080 ของ Container
3. **อุปมาเพื่อแยกความแตกต่างของคำศัพท์หลัก:**
   * **VM vs Container:** เปรียบ **Virtual Machine (VM)** เป็น **"บ้านเดี่ยว"** ที่แต่ละหลังต้องมีที่ดิน ระบบน้ำ และระบบไฟแยกของตนเอง ส่วน **Container** เปรียบเหมือน **"ห้องชุดในคอนโดมิเนียม"** ที่ใช้โครงสร้างตึกและระบบสาธารณูปโภคส่วนกลาง (OS Kernel) ร่วมกัน แต่ละห้องล็อกประตูแยกเป็นสัดส่วนจึงประหยัดพื้นที่และสร้างได้รวดเร็วกว่ามาก
   * **Dockerfile vs Docker Image vs Docker Container:**
     * **`Dockerfile`** = **"สูตรอาหาร"** (ไฟล์ข้อความที่ระบุขั้นตอนและส่วนผสมทั้งหมด)
     * **`Docker Image`** = **"กล่องอาหารแช่แข็งสำเร็จรูป"** (สร้างจากการ Build ตามสูตร มีสถานะอ่านอย่างเดียว สามารถคัดลอกส่งต่อให้เพื่อนหรืออัปโหลดขึ้นเซิร์ฟเวอร์ได้)
     * **`Docker Container`** = **"อาหารที่นำมาอุ่นเสิร์ฟจริงบนโต๊ะ"** (คือโปรแกรมที่กำลังรันอยู่จริง สามารถสร้างหลาย Container พร้อมกันจาก Image ตัวเดียวได้)

---

## 2. Virtual Machines vs Containers

```text
       Virtual Machines (Heavyweight)                    Containers (Lightweight)
       
  +---------------------------------------+      +---------------------------------------+
  | App A (v1)   | App B (v2)   | App C   |      | App A (v1)   | App B (v2)   | App C   |
  | Bins / Libs  | Bins / Libs  | Bins/Libs|     | Bins / Libs  | Bins / Libs  | Bins/Libs|
  +--------------+--------------+---------+      +--------------+--------------+---------+
  | Guest OS     | Guest OS     | Guest OS|      |        Container Engine (Docker)      |
  | (Full Linux) | (Full Linux) | (Windows|      +---------------------------------------+
  +---------------------------------------+      |       Host OS Kernel (Shared Linux)   |
  |          Hypervisor (Type 1 / 2)      |      +---------------------------------------+
  +---------------------------------------+      |          Physical Hardware            |
  |          Physical Hardware            |      +---------------------------------------+
  +---------------------------------------+      
  • บูตระดับนาที, ขนาดหลัก GBs, เปลือง RAM         • สตาร์ตระดับวินาที/มิลลิวินาที, ขนาดหลัก MBs
```

| มิติการเปรียบเทียบ | Virtual Machines (VM) | Containers (Docker) |
| :--- | :--- | :--- |
| **ระดับการแยก (Isolation)** | ฮาร์ดแวร์จำลอง (Hardware-level Virtualization) | โปรเซสในระบบปฏิบัติการ (OS-level Isolation) |
| **ระบบปฏิบัติการ (Kernel)** | แต่ละ VM มี Kernel ของตัวเองโดยสมบูรณ์ | ทุก Container ใช้ Kernel ร่วมกับ Host OS |
| **ความเร็วในการสตาร์ต** | หลายนาที (ต้องบูต OS เต็มรูปแบบ) | เสี้ยววินาที (เป็นเพียง Process ธรรมดาบน Host) |
| **การใช้ทรัพยากร** | หนัก กิน RAM และ Disk คงที่ตามที่จองไว้ | เบา กิน CPU/RAM ตามปริมาณการใช้งานจริง |

---

## 3. [ความรู้เสริม (Optional / Conceptual)] เบื้องหลังความลับของ Linux: อะไรทำให้เกิด Container?

> [!NOTE]
> เนื้อหาในหัวข้อที่ 3 และ 4 เป็น **ความรู้เสริมเชิงแนวคิด (Optional / Conceptual)** เพื่ออธิบายกลไกภายในของ Linux และ Docker Engine สำหรับผู้เริ่มต้นในสัปดาห์นี้ ขอให้มุ่งเน้นทำความเข้าใจความต่างระหว่าง VM vs Container และการใช้งาน Dockerfile / CLI เป็นหลัก

Container ไม่ใช่ "กล่องจำลองฮาร์ดแวร์" แต่คือ **"Process ปกติบน Linux ที่ถูกสวมแว่นตาพิเศษและถูกจำกัดขอบเขต"** ผ่าน 2 กลไกหลักของ Linux Kernel:

### 3.1 Linux Namespaces (การแยกมุมมอง - "สิ่งที่มองเห็น")
Namespaces ทำหน้าที่แบ่งแยกมุมมองระบบของโปรเซส ให้คิดว่าตัวเองอยู่คนเดียวในเครื่อง:
* **PID (Process ID):** ทำให้โปรเซสหลักใน Container เห็นตัวเองเป็น PID 1 เสมอ (แม้บน Host จะเป็น PID 54321)
* **NET (Network):** ให้ Container มี Network Interface, IP Address, และ Port ของตนเอง
* **MNT (Mount):** ให้ Container มองเห็นเฉพาะ Root File System ที่ตัวเองได้รับแจก
* **UTS (Host & Domain name):** กำหนด Hostname เฉพาะของ Container ได้
* **IPC (Inter-Process Communication):** แยกหน่วยความจำร่วมและคิวข้อความ
* **USER (User IDs):** ให้ผู้ใช้ใน Container เป็น root (UID 0) แต่บน Host จริงเป็นผู้ใช้ธรรมดาที่ไม่มีสิทธิ์ทำลายระบบ

### 3.2 Control Groups (cgroups - "ปริมาณทรัพยากรที่ใช้ได้")
cgroups ทำหน้าที่ควบคุมและจำกัดการบริโภคทรัพยากร ไม่ให้ Container ใดทำเครื่อง Host ค้าง:
* **CPU:** เช่น จำกัดให้ใช้ได้ไม่เกิน 1.5 คอร์ (`--cpus="1.5"`)
* **Memory:** เช่น จำกัด RAM ไว้ไม่เกิน 512 MB (`--memory="512m"`) หากใช้เกินระบบจะสั่ง OOMKilled (Out of Memory Killed) ทันที
* **Block I/O & Network Bandwidth:** จำกัดความเร็วในการอ่านเขียนดิสก์

### 3.3 สถาปัตยกรรม Docker Engine โดยสังเขป (Conceptual)
เมื่อนิสิตพิมพ์คำสั่ง `docker run` คำสั่งจะถูกส่งต่อเป็นทอดๆ ได้แก่ **`dockerd`** (Daemon หลักที่รับคำสั่งจาก CLI และจัดการ Image/Network) -> **`containerd`** (ตัวจัดการวงจรชีวิตของ Container) -> **`runc`** (Runtime ระดับล่างที่สื่อสารกับ Linux Kernel เพื่อสร้าง Namespaces และ cgroups ตามมาตรฐาน OCI)

---

## 4. [ความรู้เสริม (Optional / Conceptual)] Image Layers & Union File System (OverlayFS)

Docker Image ประกอบด้วย **Read-Only Layers ซ้อนกันเป็นชั้นๆ**:

```text
  +-------------------------------------------------------------+
  | [Container Layer] Read-Write Layer (ชั่วคราว: หายไปเมื่อลบ Container)| <- เขียนตรงนี้
  +-------------------------------------------------------------+
  | [Image Layer 4] CMD ["uvicorn", "main:app", ...]  (Read-Only)|
  | [Image Layer 3] COPY . /app                       (Read-Only)|
  | [Image Layer 2] RUN pip install -r requirements   (Read-Only)|
  | [Image Layer 1] FROM python:3.11-slim             (Read-Only)|
  +-------------------------------------------------------------+
```

* **Copy-on-Write (CoW):** เมื่อ Container ต้องการแก้ไฟล์ใน Image ระบบจะก๊อปปี้ไฟล์นั้นขึ้นมาไว้ใน Container Read-Write Layer ด้านบนสุดก่อนแก้ไข ทำให้ Base Image ด้านล่างไม่มีวันเสียหาย
* **Layer Caching:** หากโค้ดในโปรเจกต์เปลี่ยน แต่ `requirements.txt` ไม่ได้เปลี่ยน Docker จะหยิบแคชของ Layer 1 และ 2 มาใช้ทันที ทำให้ Build เสร็จในเวลาไม่กี่วินาที

---

## 5. เจาะลึกคำสั่งใน Dockerfile & Best Practices

### 5.1 เปรียบเทียบคำสั่งที่คนสับสนบ่อย:
* **`COPY` vs `ADD`:** 
  * แนะนำให้ใช้ **`COPY`** เสมอ เพราะเป็นการคัดลอกไฟล์ตรงไปตรงมา
  * `ADD` มีความสามารถพิเศษในการคลายไฟล์ `.tar.gz` อัตโนมัติและดึงไฟล์จาก URL ทางไกลได้ ซึ่งอาจทำให้เกิดความเสี่ยงด้านความปลอดภัย
* **`CMD` vs `ENTRYPOINT`:**
  * `ENTRYPOINT`: ระบุคำสั่งหลักที่ **ต้องรันเสมอ** (เปลี่ยนแปลงยาก)
  * `CMD`: ระบุอาร์กิวเมนต์เริ่มต้นที่สามารถ **ถูก Override แทนที่ได้ง่าย** เมื่อสั่ง `docker run <image> <arguments>`

---

### 5.2 [ความรู้เสริม (Optional / Conceptual)] ตัวอย่าง Dockerfile ระดับ Production (Multi-Stage Build + Non-Root User)

> [!NOTE]
> ตัวอย่างด้านล่างเป็นแนวปฏิบัติขั้นสูงสำหรับระบบ Production (ซึ่งจะนำมาประยุกต์ใช้อีกครั้งในสัปดาห์ที่ 7 และสัปดาห์ที่ 14) สำหรับ Lab 04 ในสัปดาห์นี้ นิสิตจะเริ่มต้นจากการเขียน Dockerfile แบบขั้นเดียว (Single-Stage) ที่เรียบง่ายก่อน

```dockerfile
# -------------------------------------------------------------
# Stage 1: Build & Dependencies
# -------------------------------------------------------------
FROM python:3.11-slim AS builder

WORKDIR /build

# ติดตั้ง Compiler ชั่วคราวสำหรับการ Compile library C/C++
RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# ติดตั้ง Packages ไปไว้ในโฟลเดอร์ลอย เพื่อก๊อปปี้ไป Stage ถัดไป
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# -------------------------------------------------------------
# Stage 2: Production Runtime (Clean & Lean)
# -------------------------------------------------------------
FROM python:3.11-slim AS runner

WORKDIR /app

# สร้าง Non-root User เพื่อความปลอดภัย (ห้ามรันด้วย root ใน Production!)
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# ดึงเฉพาะ Python Libraries ที่ compile เสร็จแล้วมาจาก Stage Builder
COPY --from=builder /install /usr/local

# คัดลอกเฉพาะ Source Code เข้ามา
COPY --chown=appuser:appgroup src/ /app/src/

# สลับไปใช้ Non-root user
USER appuser

EXPOSE 8080

CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมการวางคำสั่ง `COPY requirements.txt .` และ `RUN pip install ...` ไว้ก่อนคำสั่ง `COPY src/ .` ใน Dockerfile ถึงช่วยประหยัดเวลาในการ Build ได้มหาศาล?
2. หากสั่งรันโปรแกรมใน Container โดยไม่ระบุ `USER` ใดๆ โปรแกรมนั้นจะรันด้วยสิทธิ์อะไร และมีความเสี่ยงด้าน Security อย่างไร?
3. *(คำถามเสริม - Optional)* อธิบายความสัมพันธ์และหน้าที่ของ `dockerd`, `containerd`, และ `runc` ในสถาปัตยกรรมของ Docker Engine ยุคใหม่
