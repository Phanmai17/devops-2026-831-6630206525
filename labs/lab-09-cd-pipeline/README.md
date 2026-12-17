# Lab 09: Continuous Deployment (CD) Pipeline with GitHub Actions & GCP (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจกระบวนการทำ Continuous Deployment (CD) แบบอัตโนมัติจาก GitHub สู่ Production
2. เชื่อมต่อ GitHub Actions กับ Google Cloud อย่างปลอดภัยผ่าน Workload Identity Federation (WIF) โดยไม่ต้องใช้ Long-lived Service Account Key
3. ตั้งค่า CD Workflow ให้ทำงานเมื่อโค้ดถูก Merge เข้าสู่ Branch `main`
4. ตรวจสอบการทำ Zero-Downtime Rolling Update บน Google Cloud Run ผ่าน PowerShell และเว็บเบราว์เซอร์

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้ (ผสาน GitHub กับ GCP)
* **รูปแบบการใช้งาน: ทำงานต่อใน Repository เดิมจาก Lab 06/07 (`devops-my-app`) ร่วมกับ GCP Project จาก Lab 08**
* **คำชี้แจง:** แล็บนี้คือการเชื่อมโยงระบบเข้าด้วยกันแบบ End-to-End นิสิตจะนำ Repository `devops-my-app` บน GitHub มากำหนดค่า GitHub Actions Secrets และ Workload Identity Federation (WIF) เพื่อผูกสิทธิ์เข้ากับ Google Cloud Project ประจำตัวจาก Lab 08 เพื่อให้ระบบ Deploy สู่ Cloud Run อัตโนมัติเมื่อมีการ Push/Merge เข้ากิ่ง `main`

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)
1. **แผนภาพขอบเขตการทำงาน 3 ฝั่ง:**
   - **เครื่องนิสิต (Windows):** ใช้แก้ไขโค้ด สั่ง `git push` และเปิดเว็บทดสอบผลลัพธ์
   - **GitHub Actions Runner (Ubuntu):** เครื่องเซิร์ฟเวอร์ชั่วคราวของ GitHub ที่ทำหน้าที่ Build และ Push Docker Image แทนเครื่องนิสิต
   - **Google Cloud Platform (GCP):** ปลายทางที่เก็บ Docker Image (Artifact Registry) และรันเว็บแอปจริง (Cloud Run)
2. **อุปมาเรื่องสิทธิ์ (Service Account และ WIF):** Service Account คือ **"บัตรผ่านของหุ่นยนต์ส่งของ (GitHub Actions)"** แทนที่จะแจกกุญแจสำรองที่ไม่มีวันหมดอายุ (JSON Key) เราใช้ WIF เพื่อขอ **"บัตรผ่านชั่วคราวอายุ 1 ชั่วโมง"** จากระบบรักษาความปลอดภัยของ Google Cloud
3. **ความหมายของ IAM Roles 3 ตัวที่จะตั้งค่าในขั้นตอนที่ 1:**
   - `roles/run.admin`: อนุญาตให้หุ่นยนต์สั่ง Deploy และอัปเดตบริการบน Cloud Run
   - `roles/artifactregistry.writer`: อนุญาตให้หุ่นยนต์อัปโหลด Docker Image ขึ้นไปเก็บบน Artifact Registry
   - `roles/iam.serviceAccountUser`: อนุญาตให้หุ่นยนต์สั่งรัน Cloud Run ภายใต้สิทธิ์ของ Service Account ที่กำหนด

---

## ขั้นตอนการปฏิบัติการ

### 1. การตั้งค่าสิทธิ์บน GCP ผ่าน PowerShell
เปิด Windows Terminal (PowerShell) แล้วตั้งค่าตัวแปรและสิทธิ์สำหรับ Service Account ที่ GitHub Actions จะใช้เชื่อมต่อ:

```powershell
# 1. กำหนดรหัส Project ID ประจำตัวนิสิต (ที่สร้างไว้ใน Lab 08)
$env:GCP_PROJECT_ID = "ku-devops-66012345"
gcloud config set project $env:GCP_PROJECT_ID

# 2. สร้าง Service Account สำหรับ GitHub Actions CD Runner
gcloud iam service-accounts create github-cd-runner `
  --display-name="GitHub Actions CD Runner"

# 3. ผูกสิทธิ์ (IAM Roles) ที่จำเป็นสำหรับการ Deploy ในโปรเจกต์ของตนเอง
gcloud projects add-iam-policy-binding $env:GCP_PROJECT_ID `
  --member="serviceAccount:github-cd-runner@$env:GCP_PROJECT_ID.iam.gserviceaccount.com" `
  --role="roles/run.admin"

gcloud projects add-iam-policy-binding $env:GCP_PROJECT_ID `
  --member="serviceAccount:github-cd-runner@$env:GCP_PROJECT_ID.iam.gserviceaccount.com" `
  --role="roles/artifactregistry.writer"

gcloud projects add-iam-policy-binding $env:GCP_PROJECT_ID `
  --member="serviceAccount:github-cd-runner@$env:GCP_PROJECT_ID.iam.gserviceaccount.com" `
  --role="roles/iam.serviceAccountUser"
```

*(หมายเหตุ: การตั้งค่า Workload Identity Federation Pool บน GCP จัดอยู่ใน **ระดับแนวคิด (Conceptual / Optional)** อาจารย์จะเตรียมคำสั่งและสคริปต์สำเร็จรูปให้ในห้องบรรยาย เพื่อให้นิสิตมุ่งเน้นความเข้าใจการทำงานของ CD Pipeline เป็นหลัก)*

---

### 2. นำค่า Configuration ไปใส่ใน GitHub Secrets
1. เปิดเบราว์เซอร์ เข้าไปที่ **GitHub Repository ของตนเอง**
2. ไปที่ **Settings -> Secrets and variables -> Actions**
3. คลิกปุ่มสีเขียว **New repository secret** เพื่อเพิ่มค่าต่อไปนี้:
   * `GCP_PROJECT_ID`: รหัสโปรเจกต์ GCP ของนิสิต (เช่น `devops-course-66xxxx`)
   * `WIF_PROVIDER`: ค่า Full Resource Name ของ Workload Identity Provider
   * `WIF_SERVICE_ACCOUNT`: อีเมลของ Service Account (`github-cd-runner@<PROJECT_ID>.iam.gserviceaccount.com`)

---

### 3. ตรวจสอบไฟล์ Workflow `.github/workflows/cd.yml`
ใน VS Code ตรวจสอบหรือสร้างไฟล์ `.github/workflows/cd.yml`:
```yaml
name: Continuous Deployment (CD) to Cloud Run

on:
  push:
    branches: [ "main" ]

jobs:
  deploy:
    name: Build, Push, and Deploy
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write # จำเป็นสำหรับการขอ OIDC Token จาก GCP

    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4

      - name: 2. Authenticate to Google Cloud via WIF
        uses: google-github-actions/auth@v2
        with:
          workload_identity_provider: ${{ secrets.WIF_PROVIDER }}
          service_account: ${{ secrets.WIF_SERVICE_ACCOUNT }}

      - name: 3. Set up Google Cloud SDK
        uses: google-github-actions/setup-gcloud@v2

      - name: 4. Configure Docker Authentication for Artifact Registry
        run: |
          gcloud auth configure-docker asia-southeast1-docker.pkg.dev --quiet

      - name: 5. Build and Push Container Image
        run: |
          IMAGE_TAG="asia-southeast1-docker.pkg.dev/${{ secrets.GCP_PROJECT_ID }}/devops-repo/sample-api:${{ github.sha }}"
          docker build -t "$IMAGE_TAG" .
          docker push "$IMAGE_TAG"
          echo "DEPLOY_IMAGE=$IMAGE_TAG" >> $GITHUB_ENV

      - name: 6. Deploy to Google Cloud Run
        uses: google-github-actions/deploy-cloudrun@v2
        with:
          service: sample-api
          image: ${{ env.DEPLOY_IMAGE }}
          region: asia-southeast1
```

*คำอธิบายตัวแปรสำคัญในไฟล์ Workflow:*
- `${{ github.sha }}`: รหัส Commit ล่าสุดของ Git นำมาใช้เป็น Tag ของ Docker Image เพื่อให้แยกเวอร์ชันได้ชัดเจน
- `$GITHUB_ENV`: กลไกของ GitHub Actions สำหรับส่งต่อค่าตัวแปร (เช่น `DEPLOY_IMAGE`) จาก Step หนึ่งไปยัง Step ถัดไป
- `id-token: write`: สิทธิ์ให้ GitHub ออก OIDC Token ชั่วคราวเพื่อนำไปแลกสิทธิ์เข้าใช้งาน GCP ผ่าน WIF

---

### 4. ทดสอบ End-to-End Pipeline จากเครื่อง Windows
1. เปิดไฟล์ `app.py` หรือ `src/main.py` ใน VS Code บน Windows
2. แก้ไขข้อความใน API เช่น ปรับเวอร์ชันเป็น `"version": "2.0.0-automated-cd"`
3. เปิด PowerShell แล้ว Commit และ Push การเปลี่ยนแปลง:
   ```powershell
   git add .
   git commit -m "feat: release version 2.0.0 via automated CD"
   git push origin main
   ```
4. เปิดเบราว์เซอร์ไปที่แท็บ **Actions** บน GitHub เพื่อสังเกตการณ์ Job `deploy`
5. เมื่อขึ้นเครื่องหมายถูกสีเขียว ให้ทดสอบยิง Request จาก PowerShell:
   ```powershell
   $SERVICE_URL = (gcloud run services describe sample-api --platform managed --region asia-southeast1 --format 'value(status.url)')
   Invoke-RestMethod $SERVICE_URL
   ```
   * จะพบว่าคำตอบตอบกลับมาเป็นเวอร์ชัน `"2.0.0-automated-cd"` ทันที โดยที่ระบบไม่มี Downtime เลยแม้แต่วินาทีเดียว!

---

## งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ GitHub Actions CD Run ที่สำเร็จ (สีเขียว [ผ่าน])
2. ส่ง Live Cloud Run URL พร้อมระบุข้อความ JSON payload ที่ได้รับซึ่งแสดงเวอร์ชันใหม่ล่าสุด
