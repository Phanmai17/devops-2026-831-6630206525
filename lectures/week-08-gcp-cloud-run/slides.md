---
marp: true
theme: default
paginate: true
header: "03659331-66: Public Cloud & Google Cloud Run"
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
# 03659331-66: Public Cloud & Google Cloud Run
### พื้นฐานคลาวด์สาธารณะ และการส่งมอบด้วย Serverless Container
**สัปดาห์ที่ 08**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ทำไม DevOps ยุคใหม่จึงผูกพันกับ Public Cloud
2. โมเดลบริการบน Cloud: IaaS vs PaaS vs CaaS vs Serverless
3. แนะนำ Google Cloud Platform (GCP)
4. เจาะลึก Google Cloud Run: Serverless Container
5. การจัดการ Image บน Google Artifact Registry
6. การควบคุมค่าใช้จ่ายและการตั้งค่า Budget Alert
---

## Cloud Service Models (อุปมาเทียบกับการเดินทาง)
* **IaaS (Google Compute Engine):** เหมือน **เช่ารถยนต์เปล่ามาขับเอง**
  - ต้องดูแล OS, Patch ความปลอดภัย, ตั้ง Web Server เอง และจ่ายเงินตลอด 24 ชั่วโมง
* **CaaS (Google Kubernetes Engine / GKE):** เหมือน **บริหารอู่รถโดยสารหลายสายเอง**
  - ยืดหยุ่นและควบคุมได้สูง แต่มีความซับซ้อนในการดูแลคลัสเตอร์มาก
* **Serverless Containers (Google Cloud Run):** เหมือน **เรียกรถแท็กซี่**
  - โยน Docker Image ขึ้นไป Cloud จัดการ Scaling, Load Balancing และ HTTPS ให้ 100% ไม่มีผู้โดยสารไม่ต้องจ่ายค่าจอด
---

## แผนภาพลำดับชั้นของ Google Cloud Platform (GCP)
```text
Google Account -> Billing Account (กระเป๋าเงิน/เครดิต)
                      │
                      ▼
             GCP Project (กล่องแยกงานประจำตัว)
                      │
                      ▼
             Enable APIs (เปิดสวิตช์บริการ)
               ├── Artifact Registry (โกดัง Image คล้าย GHCR ในสัปดาห์ที่ 7)
               └── Cloud Run (รัน Container และสร้าง HTTPS URL อัตโนมัติ)
```
---

## ทำความเข้าใจ Cold Start และ Stateless
* **Cold Start:** เหมือน **ร้านกาแฟที่พักเครื่องชงตอนไม่มีลูกค้า** เมื่อคนแรกเข้ามาต้องรอวอร์มเครื่องชั่วครู่ (บรรเทาได้ด้วย `--min-instances=1`)
* **Stateless:** เหมือน **พนักงานพาร์ทไทม์ที่สลับกะได้ตลอดเวลา** ห้ามเก็บไฟล์ถาวรไว้ใน Container ให้เก็บใน Cloud Storage (GCS) หรือ Cloud SQL แทน
* **Graceful Shutdown (`SIGTERM`) *(Conceptual / Optional)*:** Cloud Run ส่งสัญญาณเตือนล่วงหน้า 10 วินาทีก่อนปิด Container เพื่อให้ระบบเคลียร์งานค้างอย่างปลอดภัย
---

## ทำไม Google Cloud Run ถึงเหมาะกับ DevOps?
1. **Scale to Zero (0 Instances):** เมื่อไม่มีผู้ใช้งาน จะปิด Container อัตโนมัติ **ไม่เสียค่าใช้จ่ายแม้แต่สตางค์เดียว!**
2. **Auto-scaling:** เมื่อมี Traffic ทะลักเข้ามา จะขยายจำนวน Container รองรับอัตโนมัติในเสี้ยววินาที
3. **Automatic HTTPS:** ได้ Domain พร้อมใบรับรอง SSL/TLS ทันทีโดยไม่ต้องตั้งค่า Nginx/Certbot
4. **Pay-per-use:** คิดค่าบริการตามระยะเวลาที่ CPU และ Memory ประมวลผลจริงในระดับมิลลิวินาที
---

## การเชื่อมต่อ Google Cloud SDK CLI (`gcloud`)
```bash
# 1. เข้าสู่ระบบ
gcloud auth login

# 2. ผูกกับโปรเจกต์
gcloud config set project my-devops-project-123
gcloud config set run/region asia-southeast1

# 3. สั่ง Deploy อิมเมจขึ้น Cloud Run
gcloud run deploy my-api \
  --image asia-southeast1-docker.pkg.dev/my-project/my-repo/my-api:v1 \
  --platform managed \
  --allow-unauthenticated \
  --port 8080
```
---

## การควบคุมค่าใช้จ่ายและการตั้งค่า Budget Alert
* แม้ Cloud Run จะมี Free Tier และ Scale to Zero แต่นิสิตควรตั้ง **Budget Alert** ทันทีหลังสร้างโปรเจกต์
* **ขั้นตอนบน GCP Web Console:**
  1. ไปที่เมนู **Billing -> Budgets & alerts -> Create budget**
  2. เลือก Project ประจำตัวของตนเอง (`ku-devops-<รหัสนิสิต>`)
  3. กำหนดวงเงินเตือน (เช่น $5 หรือ 100 บาท) และตั้งเกณฑ์แจ้งเตือนอีเมลที่ 50%, 90%, 100%
* **ข้อควรปฏิบัติ:** เมื่อเสร็จสิ้นการทดสอบแล็บ ให้ลบทรัพยากรที่ไม่จำเป็น (`gcloud run services delete`) ทุกครั้ง