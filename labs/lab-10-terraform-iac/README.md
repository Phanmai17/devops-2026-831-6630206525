# Lab 10: Infrastructure as Code (IaC) with Terraform (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. ติดตั้งและตั้งค่า Terraform CLI บนระบบปฏิบัติการ Windows
2. ล็อกอินสร้าง Application Default Credentials (ADC) เพื่อให้ Terraform เชื่อมต่อกับ GCP ได้อย่างถูกต้อง
3. เข้าใจหลักการ Declarative Configuration และวงจรชีวิตของ Terraform (`init`, `plan`, `apply`, `destroy`) ผ่าน PowerShell
4. จัดการ Terraform State File และตั้งค่า `.gitignore` เพื่อป้องกันข้อมูลความลับหลุดขึ้น GitHub

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: สร้างโฟลเดอร์ Infrastructure as Code (`terraform/`) ในเครื่อง**
* **คำชี้แจง:** แล็บนี้มุ่งเน้นการเรียนรู้การเขียนโค้ดนิยามโครงสร้างพื้นฐานแบบ Declarative นิสิตสร้างโฟลเดอร์ `terraform/` ในเครื่องเพื่อเขียนไฟล์ `main.tf`, `variables.tf`, และ `.gitignore` ด้วยตนเอง โดยสั่งงานเชื่อมต่อกับ Google Cloud Project ประจำตัวจาก Lab 08 โดยตรง

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)
1. **อุปมาเรื่อง IaC และ State File:** โค้ด Terraform (`.tf`) เปรียบเสมือน **"พิมพ์เขียวบ้าน"** ที่บอกผลลัพธ์ปลายทางที่ต้องการ ส่วนไฟล์ `terraform.tfstate` เปรียบเสมือน **"สมุดบัญชีคุมทรัพย์สินของช่าง"** ที่จดไว้ว่าเคยสร้างทรัพยากรใดบนคลาวด์ไปแล้ว (แนวคิด Remote Backend และ State Locking สำหรับทีมเป็นระดับแนวคิดในภาคบรรยาย ในแล็บนี้จะใช้ Local State บนเครื่องตนเอง)
2. **ความต่างระหว่าง `gcloud auth login` กับ `gcloud auth application-default login`:**
   - `gcloud auth login` ที่เคยใช้ในแล็บก่อนหน้า มีไว้ให้ **ตัวนิสิต** รันคำสั่ง `gcloud` บน PowerShell
   - `gcloud auth application-default login` (ADC) มีไว้สร้างไฟล์สิทธิ์กลางเพื่อให้ **โปรแกรม Terraform** ยืมสิทธิ์ไปเรียก Google Cloud API เพื่อสร้างทรัพยากรแทนเราได้
3. **โครงสร้างคำสั่ง HCL เบื้องต้น:** บล็อก `resource "ประเภททรัพยากร" "ชื่ออ้างอิงในโค้ด" { ... }` ใช้กำหนดทรัพยากร 1 ชิ้น โดยเราสามารถอ้างอิงค่าจากทรัพยากรหนึ่งไปยังอีกทรัพยากรหนึ่งได้ (เช่น `google_cloud_run_v2_service.app_service.uri`) และสิทธิ์ `roles/run.invoker` กับ `member = "allUsers"` คือการเปิดให้บุคคลทั่วไปเรียกดูเว็บไซต์ผ่านอินเทอร์เน็ตได้
4. **ความหมายของ `$env:TF_VAR_project_id`:** เมื่อตั้งตัวแปรสภาพแวดล้อมที่ขึ้นต้นด้วย `TF_VAR_` โปรแกรม Terraform จะนำค่านั้นไปเติมลงใน `variable "project_id"` ในไฟล์ `variables.tf` โดยอัตโนมัติ

---

## ขั้นตอนการปฏิบัติการ

### 1. ติดตั้ง Terraform บน Windows และตั้งค่า GCP Credentials
1. **ติดตั้ง Terraform CLI:**
   เปิด Windows Terminal (PowerShell) แล้วสั่งผ่าน winget:
   ```powershell
   winget install HashiCorp.Terraform
   ```
2. ปิดและเปิดหน้าต่าง PowerShell ใหม่ แล้วตรวจสอบเวอร์ชัน:
   ```powershell
   terraform version
   ```
3. **เตรียมสิทธิ์การเข้าถึง GCP สำหรับ Terraform (สำคัญมาก):**
   Terraform ต้องการ **Application Default Credentials (ADC)** ในการเรียก GCP APIs:
   ```powershell
   gcloud auth application-default login
   ```
   * ระบบจะเปิดเบราว์เซอร์ให้นิสิตล็อกอินด้วยบัญชี Google Cloud ของมหาวิทยาลัย และจะบันทึกคีย์ไว้ที่โฟลเดอร์ `%APPDATA%\gcloud\` บน Windows โดยอัตโนมัติ

---

### 2. โครงสร้างไฟล์ Terraform
สร้างโฟลเดอร์ `terraform/` และเปิดใน VS Code:
```powershell
mkdir terraform
cd terraform
code .
```

สร้างไฟล์ดังต่อไปนี้:

#### ไฟล์ `main.tf`:
```hcl
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# 1. สร้าง Artifact Registry Repository
resource "google_artifact_registry_repository" "devops_repo" {
  location      = var.region
  repository_id = var.repo_name
  description   = "Docker repository managed by Terraform from Windows"
  format        = "DOCKER"
}

# 2. สร้าง Cloud Run Service
resource "google_cloud_run_v2_service" "app_service" {
  name     = var.service_name
  location = var.region
  ingress  = "INGRESS_TRAFFIC_ALL"

  template {
    containers {
      image = "us-docker.pkg.dev/cloudrun/container/hello" # ใช้ Starter Image ตัวอย่าง
      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
      env {
        name  = "APP_ENV"
        value = "production-terraform"
      }
    }
  }
}

# 3. กำหนดสิทธิ์ให้บุคคลทั่วไปเข้าถึง Service ได้ (Public Access)
resource "google_cloud_run_v2_service_iam_member" "public_access" {
  project  = google_cloud_run_v2_service.app_service.project
  location = google_cloud_run_v2_service.app_service.location
  name     = google_cloud_run_v2_service.app_service.name
  role     = "roles/run.invoker"
  member   = "allUsers"
}

# 4. Output แสดง URL ที่ได้หลังจากการ Deploy
output "service_url" {
  description = "The deployed Cloud Run URL"
  value       = google_cloud_run_v2_service.app_service.uri
}
```

#### ไฟล์ `variables.tf`:
```hcl
variable "project_id" {
  type        = string
  description = "Google Cloud Project ID"
}

variable "region" {
  type        = string
  default     = "asia-southeast1"
}

variable "repo_name" {
  type        = string
  default     = "terraform-repo"
}

variable "service_name" {
  type        = string
  default     = "terraform-app"
}
```

#### ไฟล์ `.gitignore` (ป้องกัน State File และโฟลเดอร์ Plugin หลุดเข้า Git):
```text
.terraform/
.terraform.lock.hcl
*.tfstate
*.tfstate.backup
*.tfvars
```

---

### 3. รันคำสั่ง Terraform Lifecycle ผ่าน PowerShell

#### ขั้นตอนที่ 1: Initialize Project
ดาวน์โหลด Provider Plugins ที่จำเป็น:
```powershell
terraform init
```

#### ขั้นตอนที่ 2: Plan (พรีวิวแผนการสร้างโครงสร้างพื้นฐาน)
ส่งค่า Project ID ผ่าน Environment Variable ของ PowerShell:
```powershell
# ส่งค่า Project ID ประจำตัวนิสิต (ที่สร้างไว้ใน Lab 08)
$env:TF_VAR_project_id = "ku-devops-66012345"

terraform plan
```
* สังเกตแผนด้านล่างจะระบุ: `Plan: 3 to add, 0 to change, 0 to destroy.`

#### ขั้นตอนที่ 3: Apply (สั่งสร้างทรัพยากรจริงบน GCP)
```powershell
terraform apply
```
* โปรแกรมจะแสดงแผนการเปลี่ยนแปลงให้ตรวจสอบอีกครั้ง จากนั้นเมื่อหน้าจอถาม `Enter a value:` ให้ตรวจสอบว่าจำนวนทรัพยากรที่จะสร้างตรงตามแผน (`3 to add, 0 to change, 0 to destroy`) แล้วพิมพ์ `yes` และกด Enter เพื่อยืนยัน (การตรวจทานแผนก่อนยืนยันเป็นแนวปฏิบัติสำคัญเพื่อป้องกันการลบหรือแก้ไขระบบโดยไม่ตั้งใจ)
* รอ 1-2 นาที เมื่อสำเร็จจะแสดงผลลัพธ์:
  ```text
  Apply complete! Resources: 3 added, 0 changed, 0 destroyed.
  Outputs:
  service_url = "https://terraform-app-xxxx.asia-southeast1.run.app"
  ```
* ทดสอบเปิด URL ผ่าน PowerShell:
  ```powershell
  Start-Process (terraform output -raw service_url)
  ```

---

### 4. การ Clean up ทรัพยากรด้วยคำสั่งเดียว
เมื่อทำการทดสอบและแคปภาพหน้าจอส่งงานเรียบร้อยแล้ว ให้สั่งทำลายทรัพยากรทั้งหมดเพื่อไม่ให้เสียโควตาคลาวด์:
```powershell
terraform destroy -auto-approve
```
* ทรัพยากรทั้ง Cloud Run Service, IAM Policy, และ Artifact Registry จะถูกลบทิ้งอย่างหมดจดอัตโนมัติ

---

## งานที่ต้องส่ง (Submission)
1. ส่งไฟล์ `main.tf` และ `variables.tf` ที่เขียนขึ้น
2. ถ่ายภาพหน้าจอ Windows Terminal (PowerShell) แสดงผลลัพธ์ของ `terraform apply` ที่ระบุ `Apply complete! Resources: 3 added, 0 changed, 0 destroyed.` พร้อมแสดงค่า `service_url`
