---
marp: true
theme: default
paginate: true
header: "03659331-66: DevOps Capstone Project Showcase"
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
# 03659331-66: DevOps Capstone Project Showcase
### การนำเสนอโครงงานปฏิบัติการบูรณาการ การสาธิตสด และสรุปภาพรวมรายวิชา
**สัปดาห์ที่ 15**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ยินดีต้อนรับสู่ Joint Final Capstone Showcase
2. ลำดับและกติกาการนำเสนอผลงานร่วม 4 รายวิชา (15 - 20 นาทีต่อกลุ่ม)
3. การสาธิตสด (Live Demonstration Protocol) และแผนสำรอง (Fallback Protocol)
4. การประเมินและให้ข้อเสนอแนะ (Peer & Committee Evaluation)
5. สรุปภาพรวมองค์ความรู้ตลอด 15 สัปดาห์ และแนวทางการจัดทำ Portfolio
---

## กติกาการนำเสนอร่วม 4 รายวิชา (15 - 20 นาทีต่อกลุ่ม)
สอดคล้องกับเอกสาร `project/project-guidelines.md` (นำเสนอและสาธิตสด 12 - 15 นาที + ถามตอบ 5 นาที):
* **ช่วงที่ 1 (3 นาที):** ที่มาของปัญหา ขอบเขตระบบ และผัง Architecture (มุมมอง SAD)
* **ช่วงที่ 2 (3 นาที):** การออกแบบ UX/UI ผล Usability Testing และการใช้งานจริง (มุมมอง HCI)
* **ช่วงที่ 3 (3 นาที):** กลยุทธ์การทดสอบ กรณีทดสอบสำคัญ และรายงานผล (มุมมอง Software Testing)
* **ช่วงที่ 4 (6 นาที): LIVE DEMONSTRATION (มุมมอง DevOps)**
  - แสดงการแก้ไขโค้ด -> เปิด Pull Request -> CI Test & Security Scan
  - Merge เข้า `main` -> CD Pipeline ส่งขึ้น **Google Cloud Run**
  - ตรวจสอบหน้าเว็บจริง, `/healthz` และ Google Cloud Logging
* **ช่วงที่ 5 (5 นาที):** ถาม-ตอบเชิงลึกจากคณาจารย์ทั้ง 4 รายวิชา (Q&A)
---

## แผนเตรียมความพร้อมและแผนสำรอง (Pre-flight & Fallback Protocol)
เพื่อลดความเสี่ยงจากความหน่วงของ GitHub Actions และอินเทอร์เน็ตในห้องเรียน:
1. **Trigger Pipeline ล่วงหน้า:** เปิด PR หรือสั่ง Merge ให้ Pipeline เริ่มทำงานเบื้องหลังก่อน แล้วสลับไปอธิบายส่วน Architecture / HCI / Testing ระหว่างรอ Build จะได้ไม่เสียเวลายืนรอหน้าจอ
2. **จัดเตรียมวิดีโอสำรอง (Fallback Video):** บันทึกวิดีโอการสาธิตสดความยาว 3 - 5 นาทีไว้ล่วงหน้า 1 คืน เพื่อเปิดทดแทนทันทีหากระบบเครือข่ายขัดข้อง
3. **เช็กความพร้อมก่อนเริ่ม 30 นาที:** ทดสอบ Cloud Run URL และตรวจสอบว่า Cloud Database พร้อมใช้งาน
---

## เกณฑ์การประเมินและขอบเขตบังคับ vs ส่วนเสริม Portfolio
**สิ่งที่คณาจารย์จะร่วมประเมิน (ข้อกำหนดบังคับ):**
1. **Team Collaboration:** แบ่งงานเป็นธรรม สมาชิกทุกคนมี Commit/PR และอธิบายระบบได้
2. **Quality of Code & Container:** Dockerfile สะอาด ปลอดภัย ไม่รันด้วยสิทธิ์ `root`
3. **Automation & Security:** มี CI Tests, Security Scan (Gitleaks/Trivy), และ CD ขึ้น Cloud Run พร้อม Cloud Logging
4. **Professional Communication:** อธิบายปัญหา สถาปัตยกรรม และแนวทางแก้ไขได้อย่างชัดเจน

**ส่วนเสริมสำหรับ Portfolio (Optional ไม่บังคับ):**
* โฟลเดอร์ `terraform/` (IaC), Status Badges ใน README, และ Dashboard Prometheus/Grafana
---

## ขอแสดงความยินดีกับนิสิตทุกคน
ตลอดทั้ง 15 สัปดาห์ นิสิตได้ก้าวผ่าน:
* จากการเขียนโค้ดเดี่ยว -> สู่การทำงานร่วมกันเป็นทีมด้วย Git Flow และ Code Review
* จากการรันแอปบนเครื่อง -> สู่การบรรจุลง Container ตามมาตรฐานอุตสาหกรรม
* จากการ Deploy ด้วยมือ -> สู่ Automated CI/CD และ DevSecOps Pipeline
* จากเซิร์ฟเวอร์ในห้องแล็บ -> สู่ Google Cloud Platform และระบบเฝ้าระวัง

> **DevOps ไม่ใช่แค่เรื่องของเครื่องมือ (Tools) แต่คือวัฒนธรรมแห่งการเรียนรู้ ปรับปรุง และส่งมอบคุณค่าอย่างต่อเนื่อง**
