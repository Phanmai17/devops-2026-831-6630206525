---
marp: true
theme: default
paginate: true
header: "03659331-66: Continuous Deployment (CD) Pipeline"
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
# 03659331-66: Continuous Deployment (CD) Pipeline
### การส่งมอบซอฟต์แวร์สู่ Cloud อัตโนมัติด้วย Workload Identity Federation
**สัปดาห์ที่ 09**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: แผนภาพขอบเขต 3 ฝั่ง และบทบาท IAM
2. Continuous Delivery vs Continuous Deployment
3. กลยุทธ์การปล่อยซอฟต์แวร์ (Rolling, Blue-Green, Canary) — ระดับแนวคิด (Conceptual / Optional)
4. ปัญหาความปลอดภัยของ Long-lived Service Account Keys กับ Workload Identity Federation (WIF)
5. สร้าง End-to-End Pipeline: Merge โค้ด -> Deploy ขึ้น Cloud ทันที
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม: แผนภาพขอบเขต 3 ฝั่ง
```text
[เครื่องนิสิต (Windows)] ──git push──> [GitHub Runner (Ubuntu)] ──Deploy──> [Google Cloud (GCP)]
  - แก้ไขโค้ดใน VS Code                  - รัน Test / Build Image             - Artifact Registry
  - ทดสอบเรียก URL                      - ยืนยันตัวตนผ่าน WIF                - Cloud Run (เว็บจริง)
```
* **สิทธิ์ IAM 3 ตัวหลัก:**
  - `roles/run.admin`: สิทธิ์สั่ง Deploy และจัดการบริการ Cloud Run
  - `roles/artifactregistry.writer`: สิทธิ์ส่ง Docker Image ขึ้นคลังเก็บภาพ
  - `roles/iam.serviceAccountUser`: สิทธิ์อนุญาตให้ระบบรันงานภายใต้ Service Account
---

## Delivery vs Deployment ต่างกันอย่างไร?
* **Continuous Delivery:**
  - โค้ดผ่านการทดสอบและถูกแพ็กเป็น Artifact พร้อมปล่อยสู่ Production ตลอดเวลา
  - **มีจุดตรวจด้วยมนุษย์ (Manual Gate / Approval):** ต้องมีคนกดปุ่ม Deploy
* **Continuous Deployment:**
  - **อัตโนมัติ 100%:** เมื่อ Developer ทำการ Merge โค้ดเข้า `main` และ CI ผ่าน ระบบจะ Deploy ขึ้น Production ทันทีโดยไม่ต้องมีคนกด
* **Deployment Strategies (ระดับแนวคิด - Conceptual / Optional):**
  - **Rolling Update** (ทยอยเปลี่ยนทีละตัว), **Blue-Green** (สลับทั้งชุดทันที), **Canary** (ปล่อยให้ผู้ใช้ 5-10% ทดลองก่อน)
---

## อุปมาความปลอดภัย: กุญแจสำรอง vs บัตรผ่านชั่วคราว 1 ชั่วโมง
* **Service Account:** เปรียบเสมือน **"บัตรผ่านของหุ่นยนต์ส่งของ (GitHub Actions)"**
* **Long-lived JSON Key (วิธีเก่า):** เปรียบเสมือน **"กุญแจสำรองที่ไม่มีวันหมดอายุ"** หากไฟล์หลุด ผู้โจมตีสามารถยึด Cloud Project ได้ตลอดเวลา
* **Workload Identity Federation (WIF / OIDC):** เปรียบเสมือน **"บัตรผ่านชั่วคราวจาก รปภ. (Google STS)"** ที่ตรวจสอบ Repo และ Branch ก่อนออก Token อายุเพียง 1 ชั่วโมง (Keyless Authentication)
* *หมายเหตุ: ขั้นตอนการสร้าง WIF Pool บน GCP เป็นระดับแนวคิด (Conceptual / Optional) โดยใน Lab จะใช้สคริปต์สำเร็จรูปจากผู้สอน*
---

## แผนผัง End-to-End GitOps Pipeline
```text
[Developer]
    │ git push origin main
    ▼
[GitHub Actions Triggered]
    │
    ├── 1. Run Tests (Pytest) ──────────────> FAIL [ไม่ผ่าน] -> หยุด Pipeline
    │                                          │
    │                                          ▼ PASS [ผ่าน]
    ├── 2. Authenticate to GCP (via WIF / OIDC)
    │
    ├── 3. Build & Push Image to Google Artifact Registry
    │
    └── 4. Deploy to Google Cloud Run (Rolling Update)
            │
            ▼
[Live Production Web Service Updated Automatically!]
```