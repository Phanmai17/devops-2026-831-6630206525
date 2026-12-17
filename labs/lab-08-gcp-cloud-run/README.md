# Lab 08: Google Cloud Platform (GCP) & Cloud Run Deployment (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจหลักการแยกสภาพแวดล้อมบนคลาวด์แบบรายบุคคล (Cloud Project Isolation) เพื่อป้องกันการชนกันของทรัพยากร
2. ติดตั้งและตั้งค่า Google Cloud SDK (`gcloud` CLI) บนระบบปฏิบัติการ Windows
3. ฝึกสร้างและบริหารจัดการ Google Cloud Project ประจำตัวนิสิต พร้อมผูกบัญชีการเรียกเก็บเงิน (Billing Account) ผ่าน Command-Line
4. เปิดใช้งาน Cloud APIs, สร้าง Google Artifact Registry, และสั่ง Deploy Container ขึ้นสู่ Google Cloud Run
5. เข้าใจไวยากรณ์ PowerShell สำหรับ Cloud Engineering เช่น ตัวแปรสภาพแวดล้อม `$env:VAR` และการตัดบรรทัดด้วย Backtick (``` ` ```)

---

## ข้อกำหนดการจัดเตรียมสภาพแวดล้อมและซอร์สโค้ดสำหรับแล็บนี้
* **การจัดการ Cloud Environment: สร้าง GCP Project ประจำตัวแบบ 1 คน ต่อ 1 Project (`ku-devops-<รหัสนิสิต>`)**
* **ซอร์สโค้ดที่ใช้: ใช้โค้ดจากโฟลเดอร์ `sample-app/backend/` (หรือจาก Repository `devops-my-app` ของตนเอง)**
* **คำชี้แจง:** แล็บนี้เน้นการฝึกคำสั่งควบคุม Cloud Infrastructure โดยตรง นิสิตจะสร้าง GCP Project ของตนเองขึ้นใหม่ เพื่อป้องกันการชนกันของชื่อ Service และใช้โค้ด Backend API ที่เตรียมไว้ทดสอบ Build ผ่าน Google Cloud Build และ Deploy ขึ้นสู่ Cloud Run แบบสาธารณะ

---

## ทำความเข้าใจก่อนลงมือปฏิบัติ: ทำไมต้องแยก 1 คน ต่อ 1 GCP Project?

> [!NOTE]
> **เชื่อมโยงความรู้เดิมจากสัปดาห์ที่ 7 และพื้นฐาน PowerShell:**
> * **Google Artifact Registry** ทำหน้าที่เหมือน **GHCR** ในสัปดาห์ที่ 7 (โกดังเก็บ Docker Image) แต่ตั้งอยู่ภายใน Google Cloud ทำให้ Cloud Run ดึง Image ไปรันได้รวดเร็วและปลอดภัย
> * **Google Cloud Build** คือบริการ Build Docker Image บนเครื่องเซิร์ฟเวอร์ของ Google Cloud (แทนการรัน `docker build` บนเครื่อง Windows ของนิสิต)
> * **ความต่างของตัวแปรใน PowerShell:** ตัวแปรที่ขึ้นต้นด้วย `$env:` (เช่น `$env:GCP_PROJECT_ID`) คือ Environment Variable ที่โปรแกรมลูกอย่าง `gcloud` มองเห็นได้ ส่วนตัวแปรที่ไม่มี `$env:` (เช่น `$SERVICE_URL`) คือตัวแปรทั่วไปที่ใช้เก็บค่าชั่วคราวภายในหน้าต่าง PowerShell ปัจจุบันเท่านั้น

ในสถาปัตยกรรมคลาวด์ระดับองค์กร การนำแอปพลิเคชันหรือทีมงานหลายทีมมาแชร์ GCP Project เดียวกันโดยไม่วางแผน จะก่อให้เกิดปัญหาตามมามากมาย:
1. **การตั้งชื่อทรัพยากรชนกัน (Resource Name Collision):** ทรัพยากรอย่าง Container Registry และ Cloud Run Service จะมีชื่อซ้ำกันภายใน Project เดียวไม่ได้ หากนิสิตหลายคนสั่ง deploy ชื่อเดียวกัน โค้ดจะถูกเขียนทับ (Overwrite) ทันที
2. **ขอบเขตความปลอดภัยและสิทธิ์ (IAM Boundaries):** การแยก Project ชัดเจนช่วยให้นิสิตมีสิทธิ์ระดับ Owner ในพื้นที่ของตนเองได้อย่างปลอดภัย โดยไม่มีความเสี่ยงที่เพื่อนร่วมชั้นจะเผลอไปแก้ไขหรือลบทรัพยากรของผู้อื่น
3. **การควบคุมโควตาและงบประมาณ (Quotas & Cost Tracking):** แต่ละโปรเจกต์จะมีขีดจำกัดจำนวนการบิลด์ (Build Quota) และสามารถตรวจสอบค่าใช้จ่ายคลาวด์แยกเป็นรายบุคคลได้อย่างโปร่งใส

---

## ขั้นตอนการปฏิบัติการ

### 1. ติดตั้งและล็อกอิน Google Cloud SDK บน Windows
1. **ติดตั้ง Google Cloud CLI บน Windows:**
   เปิด Windows Terminal (PowerShell) แล้วสั่งติดตั้งผ่าน winget:
   ```powershell
   winget install Google.CloudSDK
   ```
   *(หรือดาวน์โหลดตัวติดตั้ง Google Cloud SDK Installer สำหรับ Windows จาก [https://cloud.google.com/sdk/docs/install-windows](https://cloud.google.com/sdk/docs/install-windows))*
2. ปิดและเปิด Windows Terminal (PowerShell) ใหม่เพื่อให้ระบบโหลด Environment PATH
3. **ล็อกอินเข้าสู่ระบบ Google Cloud:**
   ```powershell
   gcloud auth login
   ```
   * ระบบจะเปิดหน้าต่างเบราว์เซอร์ ให้นิสิตเลือกล็อกอินด้วยบัญชีอีเมลมหาวิทยาลัยเกษตรศาสตร์ (`@ku.th`) หรือบัญชีที่ใช้รับสิทธิ์การเรียน

---

### 2. สร้าง GCP Project ประจำตัวนิสิต (Dedicated Project Setup)

> [!IMPORTANT]
> **กฎการตั้งชื่อ GCP Project ID:**
> * Project ID จะต้องไม่ซ้ำกับใครในโลก (Globally Unique)
> * ความยาวระหว่าง 6 ถึง 30 ตัวอักษร
> * ใช้ได้เฉพาะตัวอักษรภาษาอังกฤษพิมพ์เล็ก ตัวเลข และเครื่องหมายขีดกลาง (`-`) เท่านั้น

กำหนดรูปแบบการตั้งชื่อสำหรับรายวิชานี้: `ku-devops-<รหัสนิสิต>` (เช่น `ku-devops-66012345` หรือหากซ้ำให้เติมตัวเลขต่อท้าย เช่น `ku-devops-66012345-dev`):

```powershell
# 1. กำหนด Project ID ประจำตัวนิสิตในตัวแปร PowerShell
$env:GCP_PROJECT_ID = "ku-devops-66012345"

# 2. สั่งสร้าง Project ใหม่บน Google Cloud
gcloud projects create $env:GCP_PROJECT_ID --name="DevOps Lab 66012345"

# 3. กำหนดให้โปรเจกต์นี้เป็นโปรเจกต์ปัจจุบันที่ใช้งานอยู่
gcloud config set project $env:GCP_PROJECT_ID

# 4. ตั้งค่า Default Region เป็นสิงคโปร์ (asia-southeast1 ใกล้ไทย ค่า Latency ต่ำสุด)
gcloud config set run/region asia-southeast1
```

> [!TIP]
> **ทางเลือกผ่านหน้าเว็บ (GCP Web Console) กรณีคำสั่ง CLI ติดสิทธิ์องค์กร:**  
> หากคำสั่ง `gcloud projects create` แจ้งข้อผิดพลาดเรื่องสิทธิ์ สามารถสร้าง Project ผ่านเบราว์เซอร์ได้ที่ [https://console.cloud.google.com/](https://console.cloud.google.com/) โดยคลิกที่แถบเลือกโปรเจกต์ด้านบนซ้าย -> **New Project** -> กรอกชื่อและกด **Edit** เพื่อตั้ง Project ID เป็น `ku-devops-<รหัสนิสิต>` จากนั้นกลับมารันเพียงคำสั่ง `gcloud config set project $env:GCP_PROJECT_ID` ใน PowerShell

---

### 3. ตรวจสอบและผูกบัญชีการเรียกเก็บเงิน (Billing Account) และตั้งค่า Budget Alert
ก่อนที่ Google Cloud จะอนุญาตให้สร้างทรัพยากรคอมพิวติ้งได้ โปรเจกต์จำเป็นต้องผูกกับ Billing Account ที่มีเครดิต (เช่น สิทธิ์ทดลองใช้ฟรี Google Cloud Free Trial หรือ Education Credits ที่ได้รับในวิชา):

1. **สืบค้นรหัส Billing Account ที่ตนเองมีสิทธิ์เข้าถึง:**
   ```powershell
   gcloud billing accounts list
   ```
   * สังเกตคอลัมน์ `ACCOUNT_ID` (เช่น `01ABCD-234EFG-567890`)

2. **สั่งผูก Billing Account เข้ากับโปรเจกต์ประจำตัว:**
   ```powershell
   $env:BILLING_ID = "<YOUR_ACCOUNT_ID_FROM_LIST>"
   gcloud billing projects link $env:GCP_PROJECT_ID --billing-account $env:BILLING_ID
   ```
   * ตรวจสอบว่าระบบขึ้นข้อความยืนยันการผูกบัญชีสำเร็จ
   * *(ทางเลือกผ่าน GCP Web Console: ไปที่เมนูซ้ายมือ **Billing** -> เลือก **Link a billing account** -> เลือกบัญชีเครดิตของตนเองแล้วกด **Set Account**)*

3. **ตั้งค่าการแจ้งเตือนงบประมาณ (Budget Alert) บน GCP Web Console (แนะนำอย่างยิ่ง):**
   เพื่อป้องกันค่าใช้จ่ายเกินความจำเป็นขณะฝึกปฏิบัติการ ให้นิสิตเปิด [https://console.cloud.google.com/billing](https://console.cloud.google.com/billing) แล้วทำตามขั้นตอน:
   1. เลือกเมนู **Budgets & alerts** -> กด **Create budget**
   2. ตั้งชื่อ เช่น `ku-devops-lab-budget` และเลือก Scope เฉพาะ Project `ku-devops-<รหัสนิสิต>`
   3. กำหนดยอดเงินเป้าหมายขนาดเล็ก (เช่น `5 USD` หรือ `100 THB`)
   4. ตั้งเกณฑ์การแจ้งเตือน (Thresholds) ที่ `50%`, `90%`, และ `100%` ให้ส่งอีเมลแจ้งเตือนมายังบัญชีของนิสิต แล้วกด **Finish**

---

### 4. เปิดใช้งาน Google Cloud APIs ประจำโปรเจกต์
เนื่องจากเป็นโปรเจกต์ใหม่ นิสิตต้องเปิดใช้งาน Service APIs ที่จำเป็นสำหรับการทำ Container Deployment:

> [!TIP]
> บน Windows PowerShell ใช้เครื่องหมาย Backtick (``` ` ```) ที่อยู่มุมซ้ายบนของแป้นพิมพ์สำหรับขึ้นบรรทัดใหม่

```powershell
gcloud services enable `
  run.googleapis.com `
  artifactregistry.googleapis.com `
  cloudbuild.googleapis.com
```
* รอประมาณ 30-60 วินาทีจนระบบประมวลผลเสร็จสิ้น

---

### 5. สร้าง Artifact Registry Repository ประจำโปรเจกต์
สร้าง Docker Repository สำหรับจัดเก็บ Container Image บน Google Cloud ในภูมิภาคเอเชียตะวันออกเฉียงใต้ (สิงคโปร์):

```powershell
gcloud artifacts repositories create devops-repo `
  --repository-format=docker `
  --location=asia-southeast1 `
  --description="Docker repository for DevOps course"
```

---

### 6. Build และ Push Image ผ่าน Google Cloud Build
เราจะใช้ **Google Cloud Build** ทำหน้าที่คอมไพล์โค้ดบน Cloud Runner โดยตรง โดยใช้ซอร์สโค้ด Backend API จาก `sample-app/backend/`:

```powershell
# นำทางไปยังโฟลเดอร์ backend ของ sample-app
cd sample-app/backend

# กำหนด Tag ของอิมเมจให้ตรงกับ Artifact Registry ในโปรเจกต์ของตนเอง
$env:IMAGE_URL = "asia-southeast1-docker.pkg.dev/$env:GCP_PROJECT_ID/devops-repo/sample-api:v1"

# สั่งส่งโค้ดขึ้นไป Build บน Google Cloud
gcloud builds submit --tag $env:IMAGE_URL .
```
* สังเกตหน้าจอจะแสดงสถานะการดาวน์โหลด base image, ติดตั้ง requirements, และปิดท้ายด้วย `SUCCESS`

---

### 7. Deploy Container Image ขึ้นสู่ Google Cloud Run
สั่ง Deploy Image ให้กลายเป็น Serverless Web Service บน Cloud Run ที่พร้อมรับทราฟฟิกจริงจากอินเทอร์เน็ต:

```powershell
gcloud run deploy sample-api `
  --image $env:IMAGE_URL `
  --platform managed `
  --region asia-southeast1 `
  --allow-unauthenticated `
  --port 8080
```
* เมื่อคำสั่งทำงานเสร็จ จะได้รับ **Service URL** ที่มี HTTPS เปิดใช้งานให้อัตโนมัติ (เช่น `https://sample-api-xxxx.asia-southeast1.run.app`)

---

### 8. ทดสอบเรียกใช้งาน Service บน Cloud ผ่าน PowerShell
```powershell
# ดึง Service URL มาเก็บในตัวแปรอัตโนมัติ
$SERVICE_URL = (gcloud run services describe sample-api --platform managed --region asia-southeast1 --format 'value(status.url)')

# 1. ทดสอบยิง Request ผ่าน PowerShell
Invoke-RestMethod "$SERVICE_URL/healthz"

# 2. ทดสอบเรียก endpoint ทักทาย
Invoke-RestMethod "$SERVICE_URL/api/v1/hello/Kasetsart"

# 3. เปิดหน้าเอกสาร API Docs (Swagger UI) บนเว็บเบราว์เซอร์
Start-Process "$SERVICE_URL/docs"
```

---

### 9. การตรวจสอบและจัดการทรัพยากร (Resource Observability & Clean-up)
* ตรวจสอบ Service ทั้งหมดที่กำลังรันอยู่ในโปรเจกต์:
  ```powershell
  gcloud run services list
  ```
* เมื่อสิ้นสุดการเรียนหรือทำแล็บเสร็จสิ้น หากต้องการหยุดการทำงานชั่วคราวเพื่อประหยัดโควตา สามารถลบ Service ได้ด้วยคำสั่ง:
  ```powershell
  gcloud run services delete sample-api --region asia-southeast1 --quiet
  ```

---

## งานที่ต้องส่ง (Submission)
1. ระบุรหัส Google Cloud Project ID ประจำตัวของนิสิต (`$env:GCP_PROJECT_ID`)
2. ส่งลิงก์ Live Service URL บน Cloud Run ที่เปิดเข้าใช้งาน Swagger Docs (`/docs`) ได้จริงผ่านอินเทอร์เน็ต
3. ถ่ายภาพหน้าจอ Google Cloud Console หน้า Cloud Run ของโปรเจกต์ตนเอง แสดงสถานะสีเขียว (Ready) และหน้ารายละเอียดของ Service
