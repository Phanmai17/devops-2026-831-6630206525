# Week 09: Automated Continuous Deployment (CD) with GitHub Actions & GCP

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **แยกแยะความแตกต่างระหว่าง Continuous Delivery และ Continuous Deployment ได้อย่างถูกต้อง**
2. **เข้าใจวิวัฒนาการของการยืนยันตัวตนกับ Cloud Provider:** เปรียบเทียบความเสี่ยงของ Service Account Keys กับมาตรฐาน **Workload Identity Federation (OIDC - Keyless Authentication)**
3. **ออกแบบและเขียน End-to-End CI/CD Pipeline:** เชื่อมต่อตั้งแต่การ Commit โค้ด -> Test -> Build Container -> Deploy ขึ้น Google Cloud Run อัตโนมัติ
4. **ทำความเข้าใจกลยุทธ์การปล่อยซอฟต์แวร์:** Rolling Update, Blue-Green Deployment, และ Canary Releases
5. **สร้างระบบ Automated Smoke Test & Rollback** เพื่อป้องกันไม่ให้โค้ดที่มีบั๊กส่งผลกระทบต่อผู้ใช้งานจริง

---

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (15-20 นาที)

ก่อนลงมือสร้างระบบ Continuous Deployment นิสิตควรทำความเข้าใจภาพรวม 3 ประการต่อไปนี้เพื่อลดความสับสนระหว่างการปฏิบัติการ:

### 2.1 แผนภาพขอบเขตการทำงาน 3 ฝั่ง (Execution Boundaries)
ในการทำ CD Pipeline คำสั่งต่างๆ ไม่ได้ทำงานบนเครื่องคอมพิวเตอร์ของนิสิตทั้งหมด แต่แบ่งการทำงานออกเป็น 3 สภาพแวดล้อมแยกจากกัน:

```text
  [1. เครื่องนิสิต (Windows)]          [2. GitHub Actions Runner (Ubuntu)]          [3. Google Cloud Platform (GCP)]
   - แก้ไขโค้ดใน VS Code                - ดึงโค้ดจาก GitHub (Checkout)               - Artifact Registry: เก็บ Docker Image
   - git add / commit / push   ═════>  - รัน Test และ Build Docker Image   ═════>  - Cloud Run: รันเว็บแอปให้ผู้ใช้เข้าถึง
   - ทดสอบเรียก URL ผ่านเบราว์เซอร์       - ยืนยันตัวตนด้วย WIF และสั่ง Deploy          - IAM / STS: ตรวจสอบสิทธิ์การเข้าถึง
```

### 2.2 อุปมาเปรียบเทียบ: บัญชีผู้ใช้, Service Account และ Keyless Authentication (WIF)
- **User Account (บัญชีผู้ใช้นิสิต):** เปรียบเสมือน **"บัตรประชาชนของพนักงาน"** ใช้สำหรับให้มนุษย์ล็อกอินเข้าไปจัดการระบบด้วยตนเอง
- **Service Account:** เปรียบเสมือน **"บัตรผ่านของหุ่นยนต์ส่งของ"** ที่สร้างขึ้นเพื่อให้ระบบอัตโนมัติ (เช่น GitHub Actions) นำไปใช้ปฏิบัติงานแทนมนุษย์
- **Long-lived Service Account JSON Key (วิธีเก่า):** เปรียบเสมือน **"กุญแจสำรองที่ปั๊มแจกไว้โดยไม่มีวันหมดอายุ"** หากทำไฟล์หลุดหรือถูกขโมย ผู้โจมตีสามารถไขเข้าสู่โปรเจกต์คลาวด์ได้ตลอดเวลา
- **Workload Identity Federation / OIDC (วิธีมาตรฐานสมัยใหม่):** เปรียบเสมือน **"บัตรผ่านชั่วคราวจากเจ้าหน้าที่รักษาความปลอดภัย (Google Cloud STS)"** ที่ตรวจสอบก่อนว่าคำขอมาจาก Repository และ Branch ที่ได้รับอนุญาตจริงหรือไม่ แล้วจึงออกบัตรชั่วคราวที่มีอายุใช้งานเพียง 1 ชั่วโมง

### 2.3 โครงสร้างสิทธิ์ IAM Roles ที่ใช้ในสัปดาห์นี้
การกำหนดสิทธิ์บน Google Cloud ใช้โครงสร้าง 3 ส่วนคือ **ใคร (Member)** + **ทำอะไรได้บ้าง (Role)** + **บนทรัพยากรใด (Project)** โดยบทบาทหลัก 3 ตัวที่ใช้สำหรับ CD Pipeline ได้แก่:
- `roles/run.admin`: สิทธิ์ในการสร้าง อัปเดต และจัดการบริการบน Google Cloud Run
- `roles/artifactregistry.writer`: สิทธิ์ในการอัปโหลด (Push) Docker Image ขึ้นไปจัดเก็บบน Artifact Registry
- `roles/iam.serviceAccountUser`: สิทธิ์อนุญาตให้หุ่นยนต์ Deploy สามารถสั่งให้ Cloud Run ทำงานภายใต้ Service Account เป้าหมายได้

### 2.4 พื้นฐาน HTTP Status Code และ Health Endpoint
- เมื่อโปรแกรมเว็บทำงานปกติและตอบกลับคำขอสำเร็จ เว็บเซิร์ฟเวอร์จะส่งรหัสสถานะ **HTTP 200 (OK)** กลับมา หากระบบขัดข้องจะส่งรหัสกลุ่ม **5xx** (เช่น 500 Internal Server Error)
- ช่องทาง `/health` คือ Endpoint พิเศษที่ใช้ตรวจสอบว่าแอปพลิเคชันเปิดทำงานพร้อมให้บริการแล้วหรือไม่ (ใช้ในขั้นตอน Smoke Test หลังการ Deploy)

---

## 3. Continuous Delivery vs Continuous Deployment

```text
  Continuous Integration (CI):
  [ Code ] ──> [ Build ] ──> [ Automated Test ]  [ผ่าน] ผ่านการตรวจสอบคุณภาพ

  Continuous Delivery (CD แบบที่ 1):
  [ Test ] ──> [ Release to Staging ] ──>  [ Manual Approval by Lead/PO ] ──> [ Deploy to Prod ]
  • มีจุดตรวจและอนุมัติโดยมนุษย์ก่อนขึ้น Production จริง

  Continuous Deployment (CD แบบที่ 2 - DevOps ขั้นสูงสุด):
  [ Test ] ──> [ Automated Release ] ──>  [ Deploy Directly to Production ]
  • ไม่มีมนุษย์เข้ามากดปุ่ม เมื่อเทสผ่านทุกด่าน โค้ดจะขึ้น Production อัตโนมัติในไม่กี่นาที
```

---

## 4. ความปลอดภัยในการเชื่อมต่อ: ทำไมต้องเลิกใช้ Service Account Key?

> **ระดับเนื้อหา:** แนวคิดความเสี่ยงของ JSON Key และหลักการทำงานของ WIF เป็น **เนื้อหาหลัก** ส่วนรายละเอียดการสร้าง Workload Identity Pool และ Provider บน GCP เป็น **ระดับแนวคิด (Conceptual / Optional)** โดยในคาบปฏิบัติการจะใช้สคริปต์สำเร็จรูปจากผู้สอน

ในอดีต Developer มักสร้าง **Service Account JSON Key** แล้วนำเนื้อหาไปวางใน GitHub Secrets:

```text
  [ไม่ผ่าน] วิธีเก่า (Long-Lived Key Risk):
  [ Google Cloud ] ──(สร้าง JSON Key)──> ดาวน์โหลดลงเครื่อง ──> แปะใน GitHub Secrets
  • เสี่ยงมาก! หาก Key หลุด จะไม่มีวันหมดอายุจนกว่าจะมีคนไปลบ, หมุนเวียนคีย์ (Rotation) ยาก

  [ผ่าน] วิธีใหม่ตามมาตรฐานสากล (Workload Identity Federation / Keyless OIDC):
  [ GitHub Actions ] ══════( ขอ OIDC Token ชั่วคราว )══════> [ Google Cloud STS ]
           │                                                        │
           └──────── ตรวจสอบสิทธิ์ Repo & Branch เฉพาะตัว ────────────┘
  • ไม่ต้องมีไฟล์ Key ค้างในระบบ! Token มีอายุเพียง 1 ชั่วโมงและสร้างใหม่ตามคำขอเสมอ
```

---

## 5. ตัวอย่างไฟล์ Full-Pipeline: CI/CD สู่ Google Cloud Run (สอดคล้องกับ Lab 09)

ตัวอย่างด้านล่างแสดง End-to-End Pipeline ที่ยืนยันตัวตนแบบ Keyless ผ่าน Workload Identity Federation (WIF), สร้างและส่ง Docker Image ขึ้น Google Artifact Registry, สั่ง Deploy ขึ้น Google Cloud Run และทำ Smoke Test อัตโนมัติ:

```yaml
name: Deploy to Google Cloud Run

on:
  push:
    branches: [ "main" ]

env:
  REGION: asia-southeast1
  SERVICE_NAME: sample-api

jobs:
  test:
    name: 1. CI Testing
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"
      - run: |
          pip install -r sample-app/requirements.txt pytest
          pytest sample-app/tests/

  deploy:
    name: 2. CD to Production
    needs: test  # ต้องผ่าน Test ก่อนเท่านั้นจึงจะเริ่ม Deploy
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write # จำเป็นสำหรับการขอ OIDC Token ชั่วคราวจาก Google Cloud

    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4

      - name: 2. Authenticate to Google Cloud via WIF
        uses: google-github-actions/auth@v2
        with:
          workload_identity_provider: ${{ secrets.WIF_PROVIDER }}
          service_account: ${{ secrets.WIF_SERVICE_ACCOUNT }}

      - name: 3. Set up Cloud SDK
        uses: google-github-actions/setup-gcloud@v2

      - name: 4. Configure Docker Authentication for Artifact Registry
        run: |
          gcloud auth configure-docker asia-southeast1-docker.pkg.dev --quiet

      - name: 5. Build and Push Container Image
        run: |
          IMAGE_TAG="asia-southeast1-docker.pkg.dev/${{ secrets.GCP_PROJECT_ID }}/devops-repo/${{ env.SERVICE_NAME }}:${{ github.sha }}"
          docker build -t "$IMAGE_TAG" .
          docker push "$IMAGE_TAG"
          echo "DEPLOY_IMAGE=$IMAGE_TAG" >> $GITHUB_ENV

      - name: 6. Deploy to Google Cloud Run
        id: deploy
        uses: google-github-actions/deploy-cloudrun@v2
        with:
          service: ${{ env.SERVICE_NAME }}
          image: ${{ env.DEPLOY_IMAGE }}
          region: ${{ env.REGION }}

      - name: 7. Post-Deployment Smoke Test
        run: |
          URL="${{ steps.deploy.outputs.url }}"
          echo "Testing deployed endpoint: $URL/health"
          STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$URL/health")
          if [ "$STATUS" -ne 200 ]; then
            echo "Smoke test failed with HTTP status $STATUS!"
            exit 1
          fi
          echo "Deployment verified successfully! (HTTP 200)"
```

---

## 6. Deployment Strategies (กลยุทธ์การปล่อยซอฟต์แวร์) — ระดับแนวคิด (Conceptual / Optional)

> **หมายเหตุ:** เนื้อหาส่วนนี้มุ่งเน้นความเข้าใจเชิงแนวคิดเพื่อใช้เลือกกลยุทธ์ในระบบจริง ไม่จำเป็นต้องลงมือตั้งค่า Blue-Green หรือ Canary ด้วยตนเองในคาบปฏิบัติการนี้

```text
1. Blue-Green Deployment:
   • มี 2 Environment พร้อมกัน: Blue (เวอร์ชันเก่าที่รันอยู่) และ Green (เวอร์ชันใหม่ที่รอสลับ)
   • สลับตัวกระจายทราฟฟิก (Load Balancer) ให้ผู้ใช้ 100% วิ่งไปที่ Green ทันทีเมื่อทดสอบผ่าน
   • ข้อดี: สลับได้ทันทีและย้อนกลับได้ทันที (Zero-downtime)

2. Canary Releases:
   • เปรียบเสมือนการเปิดสาขาใหม่แล้วให้ลูกค้ากลุ่มเล็ก (เช่น 5% หรือ 10%) ทดลองใช้งานก่อนเพื่อเฝ้าดูอัตราข้อผิดพลาด
   • หากไม่พบปัญหา จึงค่อยเพิ่มสัดส่วนเป็น 25% -> 50% -> 100%

3. Rolling Updates:
   • ทยอยแทนที่ Container เวอร์ชันเก่าด้วยเวอร์ชันใหม่ทีละตัว (เช่น 1 ใน 4 -> 2 ใน 4 -> ครบ 100%)
```

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดขั้นตอน Smoke Test หลังการ Deploy จึงจำเป็น แม้ว่าโค้ดจะผ่าน Unit Test ในช่วง CI มาอย่างสมบูรณ์แล้วก็ตาม?
2. อธิบายหลักการทำงานของ Canary Release และยกตัวอย่างสถานการณ์ที่กลยุทธ์นี้ช่วยป้องกันหายนะของระบบได้อย่างชัดเจน
3. หากขั้นตอน Post-deployment Smoke Test พบข้อผิดพลาด ระบบ CI/CD ที่ดีควรมีกลไกตอบสนองอย่างไรโดยอัตโนมัติ?
