# Week 10: Infrastructure as Code (IaC) with Terraform

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจปรัชญาของ Infrastructure as Code (IaC):** การจัดการคลาวด์และเน็ตเวิร์กเสมือนโค้ดโปรแกรม (Version Control, Reviewable, Reproducible)
2. **เปรียบเทียบแนวคิด Declarative (สิ่งที่ต้องการ) vs Imperative (ขั้นตอนคำสั่ง)**
3. **เข้าใจวงจรชีวิตและการทำงานของ Terraform Core & Providers:** คำสั่ง `init`, `plan`, `apply`, `destroy`
4. **วิเคราะห์ความสำคัญของ Terraform State (`terraform.tfstate`):** การ Mapping กับทรัพยากรจริง, การป้องกัน State Locking และความเสี่ยงของ State File รั่วไหล
5. **เขียนโค้ด Terraform (HashiCorp Configuration Language - HCL)** เพื่อ Provision ทรัพยากรบน Google Cloud (Cloud Run, Artifact Registry, GCS Bucket) ได้อย่างเป็นระเบียบ

---

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)

### 2.1 อุปมาเปรียบเทียบ: ClickOps, Imperative, Declarative และ State File
- **ClickOps (การคลิกสร้างบนเว็บคอนโซล):** เปรียบเสมือน **"การเดินสั่งช่างด้วยปากเปล่าทีละอย่างโดยไม่จดบันทึก"** หากต้องสร้างบ้านหลังที่สองให้เหมือนกันทุกประการจะจำรายละเอียดไม่ได้และเกิดข้อผิดพลาดง่าย
- **Imperative (คำสั่งเป็นขั้นตอน เช่น Bash/gcloud CLI):** เปรียบเสมือน **"สูตรอาหารที่ต้องบอกวิธีทำทีละขั้น"** หากมีบางอย่างทำค้างไว้แล้วต้องเขียนเงื่อนไขตรวจสอบเองทั้งหมด
- **Declarative / Terraform (ระบุผลลัพธ์ปลายทาง):** เปรียบเสมือน **"พิมพ์เขียวบ้าน (Blueprint)"** ที่ระบุเพียงว่าต้องการ 2 ห้องนอน 1 ห้องน้ำ จากนั้นผู้รับเหมา (Terraform) จะไปสำรวจหน้างานจริงแล้วคำนวณเองว่าต้องสร้างเพิ่มหรือแก้ไขจุดใด
- **Terraform State (`terraform.tfstate`):** เปรียบเสมือน **"สมุดบัญชีคุมทรัพย์สินของช่าง"** ที่จดบันทึกไว้ว่าเคยสร้างทรัพยากรใดบนคลาวด์บ้าง เพื่อให้รู้ว่าต้องแก้ไขหรือลบรายการใดในครั้งถัดไป

### 2.2 ทำความรู้จักโครงสร้างคำสั่ง HCL และตัวแปรเบื้องต้น
1. **โครงสร้างบล็อกทรัพยากร (Resource Block):**
   ```hcl
   resource "ประเภททรัพยากรของคลาวด์" "ชื่ออ้างอิงภายในโค้ด" {
     attribute = "ค่าที่ต้องการกำหนด"
   }
   ```
   สามารถนำผลลัพธ์ของทรัพยากรหนึ่งไปอ้างอิงในอีกบล็อกหนึ่งได้ เช่น `google_cloud_run_v2_service.api_service.uri`
2. **การส่งค่าตัวแปรด้วย `TF_VAR_`:** Terraform จะอ่าน Environment Variable ที่ขึ้นต้นด้วย `TF_VAR_` ไปใส่ใน `variable` ที่ชื่อตรงกันโดยอัตโนมัติ (เช่น `TF_VAR_project_id` จะถูกส่งเข้า `var.project_id`)
3. **ความต่างระหว่าง `gcloud auth login` กับ `gcloud auth application-default login` (ADC):**
   - `gcloud auth login`: ใช้ยืนยันตัวตนสำหรับ **มนุษย์** เพื่อรันคำสั่ง `gcloud` ผ่านหน้าต่าง Terminal
   - `gcloud auth application-default login`: ใช้สร้างสิทธิ์กลาง (Application Default Credentials) เพื่อให้ **โปรแกรมภายนอก** เช่น Terraform สามารถยืมสิทธิ์ไปเรียก Google Cloud API แทนนิสิตได้

---

## 3. ทำไมต้องใช้ Infrastructure as Code (IaC)?

ในอดีต การสร้าง Server, Database, หรือ Firewall บน Cloud ทำผ่านการคลิกหน้าเว็บคอนโซล (ClickOps):

```text
  [ไม่ผ่าน] ปัญหาของ ClickOps (สร้างด้วยการคลิก):
  • จดจำไม่ได้ว่าใครกดเปิดอะไรไว้บ้าง (Human Error สูง)
  • ไม่สามารถทำซ้ำได้ (จะเปิด Dev, Staging, Prod ให้เหมือนกันเป๊ะๆ ทำได้ยากมาก)
  • เกิดอาการ "Configuration Drift" (การตั้งค่าเพี้ยนไปจากเดิมโดยไม่มีประวัติบันทึก)

  [ผ่าน] ข้อดีของ Infrastructure as Code (Terraform):
  • สเปกต์ของคลาวด์อยู่ในไฟล์ Text (.tf) บันทึกเข้า Git ตรวจสอบย้อนหลังได้
  • ทำซ้ำได้ 100% (สร้าง Environment ใหม่ทั้งชุดได้ใน 1 นาที)
  • ทำลายและสร้างใหม่ได้ตามต้องการ ประหยัดค่าใช้จ่าย
```

---

## 4. Declarative vs Imperative Approach

```text
1. Imperative (สไตล์ Shell Script / gcloud CLI): "บอกวิธีทำทีละสเต็ป"
   • "สร้าง VM ขึ้นมา 1 ตัว -> ตรวจสอบว่าเสร็จไหม -> เปิด Port 80 -> ถ้ามีอยู่แล้วให้ข้าม"
   • ปัญหา: เขียนยาก ต้องดักเงื่อนไข if-else มากมายเพื่อไม่ให้สร้างซ้ำ

2. Declarative (สไตล์ Terraform / HCL): "บอกผลลัพธ์สุดท้ายที่ต้องการ (Desired State)"
   • "ฉันต้องการให้มี Cloud Run ชื่อ api ขนาด RAM 512MB จำนวน 1 ตัว"
   • Terraform จะไปเช็ก Cloud เองว่าตอนนี้มีอะไรอยู่ และจะคำนวณส่วนต่าง (Diff) เพื่อไปทำให้ถึงจุดนั้นอัตโนมัติ
```

---

## 5. หัวใจสำคัญ: The Terraform State File (`terraform.tfstate`)

Terraform รู้ได้อย่างไรว่าอะไรถูกสร้างไปแล้ว? คำตอบคือ **State File** (เปรียบเสมือนสมุดบัญชีคุมทรัพย์สินของช่าง):

```text
  [ Code (.tf files) ]        [ State File (terraform.tfstate) ]        [ Actual Cloud Resources ]
   "ฉันต้องการ Bucket A"  <═════>   "จำไว้ว่า Bucket A ถูกสร้างแล้ว"  <═════>   GCS: gs://my-bucket-a
```

> [ข้อควรระวัง] **กฎเหล็กของ Terraform State:**
> 1. **ห้าม Commit `terraform.tfstate` เข้า Git เด็ดขาด** เพราะใน State อาจมี Sensitive Data หรือค่าคอนฟิกที่สร้างขึ้นมา
> 2. **Remote Backend และ State Locking — ระดับแนวคิด (Conceptual / Optional):** ในการทำงานเป็นทีมจริงจะเก็บไฟล์ State ไว้บน Remote Backend (เช่น GCS Bucket หรือ Terraform Cloud) พร้อมเปิดระบบ **State Locking** เพื่อป้องกันไม่ให้สมาชิกสองคนสั่ง Apply พร้อมกันจนสมุดบัญชีเสียหาย (ในคาบปฏิบัติการสัปดาห์นี้ นิสิตจะฝึกใช้ Local State บนเครื่องตนเองก่อน)

---

## 6. ตัวอย่างโค้ด Terraform สำหรับสร้าง Google Cloud Run (`main.tf`)

```hcl
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
  # กำหนด Remote Backend ปลอดภัย
  # backend "gcs" {
  #   bucket = "my-tfstate-bucket"
  #   prefix = "terraform/state"
  # }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# 1. สร้าง Cloud Storage Bucket
resource "google_storage_bucket" "static_assets" {
  name          = "${var.project_id}-assets-bucket"
  location      = "ASIA-SOUTHEAST1"
  force_destroy = true

  uniform_bucket_level_access = true
}

# 2. สร้าง Google Cloud Run Service
resource "google_cloud_run_v2_service" "api_service" {
  name     = "devops-api-tf"
  location = var.region
  ingress  = "INGRESS_TRAFFIC_ALL"

  template {
    containers {
      image = "gcr.io/cloudrun/hello" # ตัวอย่างเริ่มต้น
      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
    }
  }
}

# 3. เปิดให้สาธารณะเข้าถึง Cloud Run ได้ (Unauthenticated)
resource "google_cloud_run_v2_service_iam_member" "public_access" {
  name     = google_cloud_run_v2_service.api_service.name
  location = google_cloud_run_v2_service.api_service.location
  role     = "roles/run.invoker"
  member   = "allUsers"
}

output "service_url" {
  description = "The URL of the deployed Cloud Run service"
  value       = google_cloud_run_v2_service.api_service.uri
}
```

---

## 7. วงจรคำสั่ง Terraform Workflow

```text
  [ 1. terraform init ]   ──> ดาวน์โหลด Provider Plugins ที่จำเป็น (เช่น Google Cloud Provider)
            │
            ▼
  [ 2. terraform plan ]   ──> ตรวจสอบส่วนต่างและพรีวิวสิ่งที่จะสร้าง/แก้ไข/ลบ (+ / ~ / -)
            │
            ▼
  [ 3. terraform apply ]  ──> นำแผนไปสั่ง Cloud Provider สร้างทรัพยากรจริงและอัปเดต State
            │
            ▼
  [ 4. terraform destroy] ──> ลบทุกทรัพยากรที่นิยามไว้ในโค้ดทิ้งทั้งหมดเพื่อประหยัดงบประมาณ
```

---

## 8. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. คำสั่ง `terraform plan` กับ `terraform apply` แตกต่างกันอย่างไร และทำไมในระดับองค์กรจึงต้องสั่ง `plan` ให้ทีม Review ก่อนสั่ง `apply` เสมอ?
2. อาการ "Configuration Drift" คืออะไร และ Terraform สามารถตรวจจับปัญหานี้ได้อย่างไร?
3. เพราะเหตุใดเราจึงต้องจัดเก็บ `terraform.tfstate` ไว้บน Remote Backend (เช่น GCS) พร้อมเปิดระบบ State Locking แทนที่จะเก็บไว้ในเครื่องของตนเอง?
