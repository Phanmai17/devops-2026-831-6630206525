---
marp: true
theme: default
paginate: true
header: "03659331-66: DevOps & Environment Setup"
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
# 03659331-66: DevOps & Environment Setup
### บทนำสู่วัฒนธรรม DevOps และการเตรียมสภาพแวดล้อมการพัฒนา
**สัปดาห์ที่ 01**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ความเป็นมาและความสำคัญของ DevOps
2. ปัญหาคลาสสิก: Wall of Confusion (Dev vs Ops)
3. วัฒนธรรมและหลักการสำคัญ: The Three Ways & CAMS Model
4. ภาพรวมของ DevOps Toolchain
5. แนะนำแนวทางการเรียนและการประเมินผลในรายวิชา
6. Preview: Lab 01 การติดตั้งเครื่องมือพัฒนา
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)
* **Local vs Production:**
  - **Local (เครื่องส่วนตัว):** เหมือนการทำอาหารกินเองในครัวที่บ้าน แก้ไขง่าย มีผู้ใช้งานคนเดียว
  - **Production (ระบบจริง):** เหมือนการเปิดร้านอาหาร 24 ชั่วโมง ต้องเสถียรและห้ามล่ม
* **GUI vs CLI (Terminal):**
  - งาน DevOps ใช้การพิมพ์คำสั่งผ่าน Terminal (PowerShell) เพื่อให้ทำซ้ำและสร้างระบบอัตโนมัติได้
  - คำสั่งพื้นฐาน 4 ตัว: `pwd` (ดูตำแหน่งปัจจุบัน), `ls` (ดูรายการไฟล์), `cd` (ย้ายโฟลเดอร์), `mkdir` (สร้างโฟลเดอร์)
---

## วิวัฒนาการของการส่งมอบซอฟต์แวร์
* **Waterfall Model (อดีต):**
  - วางแผน -> ออกแบบ -> เขียนโค้ด -> ทดสอบ -> ติดตั้ง
  - รอบการปล่อยงานนาน (6 เดือน - 1 ปี), ปรับเปลี่ยนตามธุรกิจยาก
* **Agile Software Development:**
  - ซอยงานเป็นรอบสั้นๆ (Sprints 1-2 สัปดาห์)
  - พัฒนาฟีเจอร์ได้เร็วขึ้น แต่ **"คอขวดตอนนำขึ้นเซิร์ฟเวอร์ยังเหมือนเดิม"**
* **DevOps (ปัจจุบัน):**
  - ทลายกำแพงระหว่าง Developer และ Operations
  - ส่งมอบซอฟต์แวร์ที่มีคุณภาพขึ้น Production ได้อย่างต่อเนื่องและปลอดภัย
---

## ปัญหาคลาสสิก: The Wall of Confusion
```text
+-----------------------+                    +-----------------------+
|      Development      |                    |      Operations       |
|  - ต้องการ Change เร็ว |    WALL OF         |  - ต้องการ Stability  |
|  - เพิ่มฟีเจอร์ใหม่ๆ      |   CONFUSION        |  - ห้ามระบบล่ม          |
|  - "On my machine OK" |  ===========>      |  - รับผิดชอบตอนพัง      |
+-----------------------+                    +-----------------------+
```
* **อุปมา:** Dev คือ "เชฟที่ต้องการออกเมนูใหม่ให้เร็ว" ส่วน Ops คือ "ผู้จัดการร้านที่ต้องดูแลไม่ให้ครัวล่มและให้บริการได้ตลอด 24 ชม."
* **ผลลัพธ์:** การโยนงานข้ามกำแพง โทษกันไปมาเมื่อเกิดปัญหา และความล่าช้าในการแก้ไข
---

## หัวใจของ DevOps: The Three Ways
1. **The First Way: Flow (การไหลของงาน)**
   - เร่งความเร็วในการส่งมอบคุณค่าจาก Development -> Operations -> ลูกค้า
   - ลดขนาดชิ้นงาน (Small batch sizes), ขจัดคอขวด
2. **The Second Way: Feedback Loops (วงจรการป้อนกลับ)**
   - ตรวจจับข้อผิดพลาดให้เร็วที่สุด (Fail Fast, Fix Fast)
   - ป้อนข้อมูลจาก Production กลับมายังทีม Dev แบบ Real-time
3. **The Third Way: Continual Learning & Experimentation**
   - วัฒนธรรมที่กล้าทดลอง ไม่กล่าวโทษเมื่อเกิดข้อผิดพลาด (Blameless Culture)
---

## CAMS Model สำหรับการประเมิน DevOps
* **C - Culture:** ความร่วมมือ การสื่อสาร และความรับผิดชอบร่วมกัน
* **A - Automation:** ทำให้ทุกขั้นตอนเป็นอัตโนมัติ (Build, Test, Deploy)
* **M - Measurement:** ตัดสินใจด้วยข้อมูล (Metrics, MTTR, Deployment Frequency)
* **S - Sharing:** การแบ่งปันองค์ความรู้ โค้ด และเครื่องมือร่วมกัน
---

## DORA Metrics: 4 ตัวชี้วัดระดับโลก
1. **Deployment Frequency:** ความถี่ในการ Deploy ขึ้น Production (Elite = หลายครั้งต่อวัน)
2. **Lead Time for Changes:** เวลาตั้งแต่เริ่ม Commit โค้ดจนขึ้น Production (Elite < 1 วัน)
3. **Change Failure Rate:** อัตราส่วนของการ Deploy ที่ทำให้ระบบล่ม (Elite < 5% - 15%)
4. **Time to Restore Service (MTTR):** เวลาเฉลี่ยในการกู้ระบบเมื่อเกิดปัญหา (Elite < 1 ชม.)
---

## ภาพรวม DevOps Toolchain ตลอดภาคการศึกษา
* **Code & Version Control:** Git, GitHub
* **Containerization:** Docker, Docker Compose
* **Continuous Integration (CI):** GitHub Actions, Pytest
* **Package & Registry:** GitHub Container Registry (GHCR), Google Artifact Registry
* **Infrastructure as Code (IaC):** Terraform
* **Public Cloud Deployment (CD):** Google Cloud Platform (Google Cloud Run)
* **Observability & Monitoring:** Prometheus, Grafana, Cloud Logging
* **DevSecOps:** Gitleaks, Trivy Container Scanning
---

## แนะนำข้อตกลงและสัดส่วนคะแนน
* **Lab ปฏิบัติการรายสัปดาห์:** **40%** (ลงมือทำจริงทุกสัปดาห์)
* **แบบทดสอบ / สอบปฏิบัติการกลางภาค:** **20%** (ทดสอบความเข้าใจ)
* **โครงงานกลุ่ม (DevOps Capstone Project):** **30%** (กลุ่มละ 3-4 คน)
* **การมีส่วนร่วมและการเข้าชั้นเรียน:** **10%**

> **เป้าหมายของวิชา:** เมื่อจบเทอม นิสิตทุกคนจะต้องมี Portfolio โปรเจกต์ที่มี CI/CD Pipeline รันขึ้น Cloud จริงอย่างเป็นมืออาชีพ