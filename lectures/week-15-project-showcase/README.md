# Week 15: DevOps Capstone Project Showcase & Professional Portfolio

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **สังเคราะห์องค์ความรู้ทั้งหมดตลอด 15 สัปดาห์:** นำเสนอระบบซอฟต์แวร์ที่มีวงจรส่งมอบแบบ DevOps เต็มรูปแบบ
2. **ปฏิบัติตามเกณฑ์ Live Demonstration Protocol และแผนสำรอง:** สาธิตการแก้ไขโค้ด -> การรัน CI อัตโนมัติ -> การ Deploy ขึ้น Google Cloud Run แบบ Zero-Downtime ได้อย่างราบรื่น
3. **สื่อสารสถาปัตยกรรมระดับวิศวกร (Architecture Walkthrough):** อธิบายผังระบบ, CI/CD Pipeline, Security Gates, และ Logs/Monitoring ได้อย่างชัดเจน
4. **จัดทำ Repository Portfolio ระดับมาตรฐานวิชาชีพ:** ปรับปรุง README, ผังสถาปัตยกรรม และ Status Badges เพื่อใช้ประกอบการสมัครงานสาย Software Engineer / DevOps Engineer

---

## 2. พื้นฐานที่ควรรู้ก่อนนำเสนอ (Communication & Architecture Readiness)
นิสิตทุกคนในกลุ่มควรเตรียมคำอธิบายแนวคิดสำคัญด้วยภาษาที่เข้าใจง่ายสำหรับช่วงถามตอบ ดังนี้:
* **Zero-Downtime Deployment:** การที่ Google Cloud Run สร้าง Revision ใหม่ให้พร้อมทำงานก่อนแล้วจึงสลับทราฟฟิกผู้ใช้ไปยังเวอร์ชันใหม่ ทำให้ผู้ใช้ไม่พบหน้าเว็บล่มระหว่างการอัปเดต
* **Non-root Container:** การสร้างผู้ใช้สิทธิ์ปกติภายใน Dockerfile แทนการใช้สิทธิ์ `root` เพื่อจำกัดความเสียหายหากแอปพลิเคชันถูกโจมตี
* **CI/CD และ Security Gate:** ระบบตรวจสอบคุณภาพและความปลอดภัยอัตโนมัติ (Linter, Automated Tests, Gitleaks, Trivy) ที่ทำหน้าที่คัดกรองโค้ดก่อนอนุญาตให้ส่งมอบขึ้นระบบจริง

---

## 3. กติกาและเกณฑ์การนำเสนอโครงงานกลุ่ม (Joint Final Showcase)

เพื่อให้สอดคล้องกับเกณฑ์โครงงานบูรณาการ 4 รายวิชา (`project/project-guidelines.md`) แต่ละกลุ่มจะมีเวลาในการนำเสนอรวมทั้งสิ้น **15 - 20 นาที** (นำเสนอและสาธิตสด **12 - 15 นาที** + ถามตอบโดยคณาจารย์ทั้ง 4 รายวิชา **5 นาที**):

```text
  [ นาทีที่ 0 - 3  ] ──> แนะนำปัญหา ขอบเขตระบบ และผัง Architecture (มุมมอง SAD)
  [ นาทีที่ 3 - 6  ] ──> แสดงการออกแบบ UX/UI ผล Usability Testing และการใช้งานจริง (มุมมอง HCI)
  [ นาทีที่ 6 - 9  ] ──> สรุปกลยุทธ์การทดสอบ กรณีทดสอบสำคัญ และรายงานคุณภาพ (มุมมอง Software Testing)
  [ นาทีที่ 9 - 15 ] ──> Live Demonstration ระบบ DevOps Pipeline, Security Scan และ Logs (มุมมอง DevOps)
  [ นาทีที่ 15 - 20] ──> ถามตอบเชิงลึกและตรวจโค้ดรายบุคคล (Q&A and Code Review)
```

---

## 4. ขั้นตอนการสาธิตระบบสด (Live Demonstration Protocol) และแผนสำรอง

### 4.1 ขั้นตอนการสาธิตสด 4 สเต็ป
```text
Step 1: Code Change & Pull Request
  - สมาชิกในกลุ่มแก้ไขโค้ดบน Feature Branch (เช่น ปรับข้อความหรือเพิ่มองค์ประกอบในหน้าเว็บ)
  - ทำการ Commit และเปิด Pull Request เข้าสู่กิ่ง main
  - แสดงหน้าจอ GitHub Actions CI ที่รัน Linter, Automated Tests และ Security Scan (Gitleaks / Trivy)

Step 2: Automated Merge & Continuous Deployment
  - เมื่อ CI ผ่านทั้งหมด ทำการ Merge PR เข้าสู่ main
  - แสดงหน้าจอ CD Pipeline ที่ทำการ Build Container Image ส่งขึ้น Registry
  - อัปเดต Revision ใหม่ขึ้นบน Google Cloud Run โดยอัตโนมัติ

Step 3: Zero-Downtime & Live Verification
  - เปิด URL ของ Production บน Google Cloud Run เพื่อยืนยันว่าฟีเจอร์ใหม่ปรากฏขึ้นและระบบทำงานได้ปกติ

Step 4: Observability & Health Check Verification
  - เรียกตรวจสอบ Endpoint /healthz และเปิดหน้าจอ Google Cloud Logging (Logs Explorer) เพื่อแสดง Log การทำงานล่าสุด
  - (ส่วนเสริม Optional) แสดงกราฟจาก Prometheus / Grafana หากกลุ่มมีการติดตั้งเพิ่มเติม
```

### 4.2 แผนเตรียมความพร้อมและแผนสำรอง (Live Demo Pre-flight & Fallback Protocol)
เนื่องจากกระบวนการ Build Docker Image และสแกนช่องโหว่บน GitHub Actions อาจใช้เวลา 3 - 5 นาที และอาจได้รับผลกระทบจากความเร็วอินเทอร์เน็ตในห้องเรียน นิสิตควรปฏิบัติตามแนวทางต่อไปนี้:
1. **เทคนิคสั่ง Trigger Pipeline ล่วงหน้า (Parallel Presentation):** แนะนำให้เปิด PR หรือสั่ง Merge เพื่อกระตุ้นให้ GitHub Actions เริ่มทำงานก่อน จากนั้นสลับไปนำเสนอส่วน Architecture (SAD), UX/UI (HCI) หรือรายงานผลทดสอบ (Testing) ระหว่างรอ Pipeline ทำงานเบื้องหลัง แล้วจึงสลับกลับมาแสดงผลลัพธ์เมื่อ Pipeline ผ่านเรียบร้อย
2. **จัดทำวิดีโอสำรอง (Fallback Video):** ทุกกลุ่มต้องบันทึกวิดีโอการสาธิตครบทั้ง 4 ขั้นตอนล่วงหน้าอย่างน้อย 1 คืน (ความยาวไม่เกิน 3 - 5 นาที) เก็บไว้ในเครื่องนำเสนอ เพื่อใช้เปิดทดแทนทันทีหากอินเทอร์เน็ตห้องเรียนขัดข้องหรือ GitHub Actions ค้าง
3. **ตรวจสอบสถานะก่อนขึ้นนำเสนอ 30 นาที:** ตรวจสอบว่า Cloud Run URL เปิดใช้งานได้, Cloud Database ไม่ติดสถานะพักการทำงาน (Sleep/Paused) และบัญชี GitHub ล็อกอินพร้อมใช้งาน

---

## 5. การปรับแต่ง Repository ให้เป็น Portfolio มาตรฐานวิชาชีพ

### 5.1 ข้อกำหนดบังคับของรายวิชา (Mandatory Checklist)
* [ ] **README.md ที่สมบูรณ์:** ระบุภาพรวมระบบ รายชื่อสมาชิกพร้อมบทบาท คู่มือการรันบนเครื่อง Local (`docker compose up`) และลิงก์ Production URL
* [ ] **System Architecture Diagram:** มีแผนภาพแสดงการเชื่อมต่อระหว่างระบบ (วาดด้วย Mermaid, draw.io หรือ Excalidraw)
* [ ] **Automated CI/CD & Security Workflows:** มีไฟล์ Workflow ใน `.github/workflows/` ที่รัน Automated Tests, Security Scan (Gitleaks / Trivy) และ Auto-Deploy ขึ้น Cloud Run ได้จริง
* [ ] **Clean Commit History:** มีประวัติการ Commit และ Pull Request ที่สม่ำเสมอจากสมาชิกทุกคน

### 5.2 ส่วนเสริมเพื่อยกระดับ Portfolio (Optional Enhancements)
* [ ] **Status Badges ใน README:** ติดตราแสดงสถานะการรัน CI/CD (เช่น GitHub Actions Workflow Badge)
* [ ] **Infrastructure as Code (`terraform/`):** มีสคริปต์ Terraform สำหรับ Provision ทรัพยากรบนคลาวด์ซ้ำได้
* [ ] **Advanced Observability Dashboard:** ติดตั้ง Prometheus / Grafana แสดงค่า Request Rate (RPS) และ Latency (p95) เพิ่มเติมจาก Google Cloud Logging

---

## 6. สรุปภาพรวมองค์ความรู้ตลอดภาคการศึกษา (Course Retrospective)

```text
    "DevOps ไม่ใช่เพียงแค่เครื่องมือ Docker, Kubernetes หรือ GitHub Actions
     แต่คือวัฒนธรรมแห่งการเรียนรู้ ความร่วมมือ และการส่งมอบซอฟต์แวร์ที่มีคุณภาพ
     สู่มือของผู้ใช้งานได้อย่างต่อเนื่อง รวดเร็ว และปลอดภัย"
```

ขอแสดงความยินดีกับนิสิตทุกคนที่ผ่านการลงมือปฏิบัติการจริงตลอด 15 สัปดาห์ และขอให้นำองค์ความรู้นี้ไปต่อยอดในเส้นทางวิศวกรซอฟต์แวร์ต่อไป
