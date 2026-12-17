# เอกสารประกอบการสอน
## วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)

**ผู้สอน: อ.บุญชู จิตนุพงศ์**  
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

# ประมวลการสอน (Course Syllabus)
# เอกสารประมวลการสอน (Course Syllabus) - ฉบับปรับปรุง
**ประจำภาคปลาย ปีการศึกษา 2568**

---

### 1. ข้อมูลทั่วไปของรายวิชา
* **คณะ:** วิทยาศาสตร์ ศรีราชา 
* **ภาควิชา:** วิทยาการคอมพิวเตอร์และสารสนเทศ
* **หลักสูตร:** วิทยาศาสตรบัณฑิต สาขาวิชาวิทยาการและเทคโนโลยีดิจิทัล (Bachelor of Science Program in Digital Science and Technology)
* **รหัสรายวิชา:** 03659331-66
* **ชื่อรายวิชา:** การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (Software Continuous Development, Integration and Deployment)
* **จำนวนหน่วยกิต:** 1(0-2-5) *(บรรยาย 0 ชั่วโมง - ปฏิบัติการ 2 ชั่วโมง - ศึกษาค้นคว้าด้วยตนเอง 5 ชั่วโมง)*
* **วิชาที่ต้องเรียนมาก่อน:** 03659321-66 ระบบฐานข้อมูลและปฏิบัติการเบื้องต้น (Database System and Laboratory)

---

### 2. อาจารย์ผู้สอนและช่องทางการติดต่อ
* **อาจารย์ผู้สอน:** อ.บุญชู จิตนุพงศ์ (email: [jitnupong.b@live.ku.th](mailto:jitnupong.b@live.ku.th))
* **ชั่วโมงทำการเพื่อให้คำปรึกษาแก่นิสิต (Office Hours):** 
  * วันพฤหัสบดี เวลา 09.00 – 12.00 น. ณ ห้องพักอาจารย์ภาควิชาฯ ชั้น 7 อาคาร 26
  * ติดต่อออนไลน์: MS Teams และ GitHub Classroom

---

### 3. คำอธิบายรายวิชา (Course Description)
ศึกษาหลักการและแนวคิดของการพัฒนาซอฟต์แวร์ด้วยแนวคิด DevOps การพัฒนาซอฟต์แวร์อย่างต่อเนื่อง การควบคุมเวอร์ชันของซอฟต์แวร์ การบูรณาการซอฟต์แวร์อย่างต่อเนื่อง สภาพแวดล้อมการพัฒนาซอฟต์แวร์ การสร้างซอฟต์แวร์อัตโนมัติ การส่งมอบและการนำซอฟต์แวร์ไปใช้อย่างต่อเนื่อง

*(Software development with DevOps concept, Continuous software development, Software versioning control, Continuous software integration, Software development environments, Automatic software building, Continuous software delivery and deployment)*

---

### 4. ผลลัพธ์การเรียนรู้ระดับรายวิชา (CLOs)
* **CLO1:** ประยุกต์ใช้แนวคิด DevOps และวัฒนธรรมการทำงานแบบร่วมมือเพื่อการพัฒนาซอฟต์แวร์ได้ (สอดคล้องกับ PLO1, PLO2)
* **CLO2:** อธิบายวิธีคิดและออกแบบกระบวนการพัฒนาซอฟต์แวร์แบบต่อเนื่อง (CI/CD Pipeline) ได้ (สอดคล้องกับ PLO1, PLO2, PLO3)
* **CLO3:** จัดเตรียมสภาพแวดล้อม ส่งมอบ และติดตั้งซอฟต์แวร์บนระบบคลาวด์ภายนอกแบบอัตโนมัติได้อย่างปลอดภัยและมีเสถียรภาพ (สอดคล้องกับ PLO2, PLO3, PLO4)

---

### 5. แผนการจัดการเรียนการสอน 15 สัปดาห์ (Course Schedule)

| สัปดาห์ | หัวข้อเนื้อหา (Topic) | กิจกรรมปฏิบัติการ (Laboratory) | สอดคล้อง CLO |
| :---: | :--- | :--- | :---: |
| **1** | **Course Overview & DevOps Culture**<br>- ความเป็นมาของ DevOps และ Agile Mindset<br>- Pain Points ของ Traditional SDLC vs DevOps | **Lab 01:** ติดตั้งและเตรียมเครื่องมือพัฒนา (Git, VS Code, Docker Desktop, GitHub Student Pack) | CLO1 |
| **2** | **Version Control with Git & GitHub**<br>- สถาปัตยกรรม Git (Working directory, Staging, Local/Remote)<br>- การจัดการ Repository และ Git Basic Commands | **Lab 02:** ฝึกฝนคำสั่ง Git พื้นฐาน (init, add, commit, push, pull, branch, log, diff, SSH config) | CLO1 |
| **3** | **Git Collaboration & Branching Strategy**<br>- GitFlow vs Trunk-Based Development<br>- Best Practices ในการเปิด Pull Request และ Code Review | **Lab 03:** ทำงานร่วมกันเป็นทีม, แก้ไข Merge Conflict, และสร้าง Pull Request พร้อม Review | CLO1, CLO2 |
| **4** | **Containerization Basics with Docker**<br>- ทำไมต้อง Container? (VM vs Container)<br>- Docker Architecture (Daemon, Client, Image, Container) | **Lab 04:** เขียน Dockerfile สำหรับ Web API, Build Image, Port Forwarding, และ Environment Variables | CLO2, CLO3 |
| **5** | **Multi-Container with Docker Compose**<br>- Service Orchestration บนเครื่อง Local<br>- Networking, Volumes, และ Data Persistence | **Lab 05:** เขียน `docker-compose.yml` เพื่อรัน Web API เชื่อมต่อกับฐานข้อมูล PostgreSQL | CLO2, CLO3 |
| **6** | **Continuous Integration (CI) with GitHub Actions**<br>- ทำความเข้าใจ Core Concepts ของ CI<br>- GitHub Actions Components: Events, Workflows, Jobs, Steps, Runners | **Lab 06:** เขียน `.github/workflows/ci.yml` รัน Automated Linter และ Unit Tests ทุกครั้งที่มีการ Push/PR | CLO2 |
| **7** | **Container CI Pipeline & Package Registry**<br>- Container Registry Concepts<br>- GitHub Container Registry (GHCR) & Google Artifact Registry | **Lab 07:** ทำ Automated Pipeline: Unit Test -> Build Docker Image -> Tag Semantic Version -> Push ขึ้น GHCR | CLO2, CLO3 |
| **-** | **การประเมินผลกลางภาค (Midterm Practical Examination)**<br>*ทดสอบปฏิบัติการจับเวลา: แก้ไขโค้ด + Git Conflict + เขียน Dockerfile + ตั้งค่า CI Workflow* | - | CLO1, CLO2 |
| **8** | **Public Cloud Fundamentals with Google Cloud (GCP)**<br>- แนะนำ Cloud Services และ Serverless Container Concept<br>- ทำความรู้จัก Google Cloud Run & Google Artifact Registry | **Lab 08:** ติดตั้ง `gcloud` CLI, ตั้งค่า GCP Project, และทดลอง Deploy Container ไปยัง Google Cloud Run | CLO3 |
| **9** | **Continuous Deployment (CD) Pipeline to Cloud**<br>- หลักการ Continuous Delivery vs Continuous Deployment<br>- การเชื่อมต่อ GitHub Actions ไปยัง GCP ผ่าน Workload Identity Federation (ปลอดภัยไร้ Key) | **Lab 09:** สร้าง Pipeline สมบูรณ์แบบ (End-to-End): Push โค้ด -> รัน Test -> Build Image -> Deploy สู่ Cloud Run อัตโนมัติ | CLO2, CLO3 |
| **10** | **Infrastructure as Code (IaC) with Terraform**<br>- แนวคิด Declarative Infrastructure และข้อดีของ IaC<br>- Terraform Core Workflow: `init`, `plan`, `apply`, `destroy` และ State Management | **Lab 10:** เขียน Terraform scripts เพื่อสร้าง Artifact Registry และ Cloud Run Service บน GCP โดยอัตโนมัติ | CLO3 |
| **11** | **Introduction to Kubernetes (K8s)**<br>- ทำไมต้องมี Container Orchestrator ระดับ Production<br>- สถาปัตยกรรม K8s: Master/Worker Nodes, Pods, Deployments, Services | **Lab 11:** ทดลองรัน Local Kubernetes Cluster ผ่าน Minikube หรือ K3d และ Deploy Pod/Service | CLO3 |
| **12** | **Application Monitoring & Observability**<br>- 3 เสาหลักของ Observability: Metrics, Logs, Traces<br>- ทำความเข้าใจ Time-Series Database และ Dashboards | **Lab 12:** ติดตั้ง Prometheus & Grafana เพื่อ Monitor Metrics (Request rate, Error rate, Latency, CPU/Memory) | CLO3 |
| **13** | **Centralized Logging & Error Tracking**<br>- Standard Output vs File Logging ในโลก Container<br>- Centralized Log Aggregation (Google Cloud Logging / Grafana Loki) | **Lab 13:** เก็บ Log เข้าศูนย์กลาง, ค้นหา Query Log ข้อผิดพลาด (5xx), และตั้งค่า Alert แจ้งเตือน | CLO3 |
| **14** | **DevSecOps: Security in CI/CD Pipeline**<br>- Shift-Left Security Concept<br>- ตรวจจับช่องโหว่: Secret Scanning, Static Code Analysis, Container Vulnerability Scan | **Lab 14:** ติดตั้ง Trivy และ Gitleaks ใน GitHub Actions เพื่อบล็อกโค้ดที่มีช่องโหว่หรือรหัสผ่านรั่วไหล | CLO1, CLO2 |
| **15** | **DevOps Capstone Project Presentation**<br>- นำเสนอโครงงานกลุ่ม DevOps Pipeline แบบ Live Demonstration<br>- สรุปภาพรวมหลักสูตรและแลกเปลี่ยน Feedback | **Lab 15:** Live Demo ระบบ, รายงานผลการวัดผล Pipeline, และ Peer Review | CLO1, CLO2, CLO3 |

---

### 6. การวัดผลและการประเมินผล (Assessment & Grading)

| วิธีการประเมิน | สัดส่วนคะแนน | CLO1 | CLO2 | CLO3 |
| :--- | :---: | :---: | :---: | :---: |
| 1. แบบฝึกหัดและรายงานปฏิบัติการในห้อง Lab (Weekly Hands-on Labs) | **40%** | [ผ่าน] | [ผ่าน] | [ผ่าน] |
| 2. การทดสอบวัดความรู้/แบบทดสอบปฏิบัติการ (Quizzes & Midterm Lab Test) | **20%** | [ผ่าน] | [ผ่าน] | |
| 3. โครงงานปฏิบัติการกลุ่ม (DevOps Capstone Project) | **30%** | [ผ่าน] | [ผ่าน] | [ผ่าน] |
| 4. การเข้าชั้นเรียนและการมีส่วนร่วม (Class Participation & Professionalism) | **10%** | | [ผ่าน] | |
| **รวม** | **100%** | | | |

#### เกณฑ์ระดับคะแนน (Grading Criteria)
* **A:** 80 - 100
* **B+:** 75 - 79
* **B:** 70 - 74
* **C+:** 65 - 69
* **C:** 60 - 64
* **D+:** 55 - 59
* **D:** 50 - 54
* **F:** < 50

---

### 7. ทรัพยากรและเครื่องมือสำคัญ (Tools & Resources)
1. **Source Code & CI/CD Platform:** [GitHub](https://github.com) & [GitHub Actions](https://github.com/features/actions)
2. **Container Platform:** [Docker Desktop](https://www.docker.com/) / Docker Engine
3. **Public Cloud Provider:** [Google Cloud Platform (GCP)](https://cloud.google.com/) (Google Cloud Run & Artifact Registry)
4. **Infrastructure as Code:** [Terraform by HashiCorp](https://www.terraform.io/)
5. **Observability:** Prometheus, Grafana, Google Cloud Operations (Cloud Logging & Monitoring)
6. **Security Tools:** Trivy (Aquasecurity), Gitleaks
7. **หนังสือและแหล่งค้นคว้าอ้างอิง:**
   - Morris, K. (2020). *Infrastructure as Code* (2nd ed.). O'Reilly Media.
   - Kim, G., Humble, J., Debois, P., Willis, J., & Forsgren, N. (2021). *The DevOps Handbook* (2nd ed.). IT Revolution Press.
   - Google Cloud Architecture Center: [https://cloud.google.com/architecture](https://cloud.google.com/architecture)


---

# Week 01: Introduction to DevOps Culture & Developer Environment Setup

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **อธิบายวิวัฒนาการ** ของกระบวนการส่งมอบซอฟต์แวร์ตั้งแต่ Waterfall, Agile จนถึง DevOps ได้อย่างถูกต้อง
2. **วิเคราะห์ปัญหา "Wall of Confusion"** ที่เกิดขึ้นระหว่างทีม Development และ Operations พร้อมระบุผลกระทบต่อธุรกิจ
3. **อธิบายเสาหลักสำคัญของ DevOps** ได้แก่ *The Three Ways*, *CAMS Model* และ *DORA Metrics*
4. **ทำความเข้าใจวงจร DevOps Toolchain (Infinite Loop)** ตั้งแต่การวางแผนไปจนถึงการมอนิเตอร์บน Production
5. **จัดเตรียมสภาพแวดล้อมการพัฒนา (Developer Environment)** บนเครื่องของตนเองได้อย่างถูกต้องและพร้อมสำหรับการทำงานตลอดภาคการศึกษา

---

## 2. The Evolution of Software Delivery (วิวัฒนาการของการส่งมอบซอฟต์แวร์)

ในอดีต กระบวนการสร้างและส่งมอบซอฟต์แวร์ดำเนินไปด้วยความเชื่องช้าและมีช่องว่างขนาดใหญ่ระหว่างผู้สร้างและผู้ดูแลระบบ:

```text
+-----------------------------------------------------------------------------------+
| 1. Waterfall Era (อดีต): วงจรยาวนาน 6 เดือน - 1 ปี                                  |
|   [ Requirements ] -> [ Architecture ] -> [ Coding ] -> [ Testing ] -> [ Deploy ] |
|   * ปัญหา: ปรับเปลี่ยนความต้องการของธุรกิจยาก, พบข้อผิดพลาดช้าตอนส่งงาน             |
+-----------------------------------------------------------------------------------+
                                          ⬇
+-----------------------------------------------------------------------------------+
| 2. Agile Era (ยุคเปลี่ยนผ่าน): รอบสั้น 1 - 2 สัปดาห์ (Sprint)                        |
|   [ Plan & Code ]  [ Test Feature ] ->  [ รอส่งมอบขึ้น Production ]            |
|   * ปัญหา: พัฒนาฟีเจอร์ได้เร็ว แต่ "คอขวดตอนนำขึ้น Server จริงยังเหมือนเดิม"        |
+-----------------------------------------------------------------------------------+
                                          ⬇
+-----------------------------------------------------------------------------------+
| 3. DevOps Era (ปัจจุบัน): การส่งมอบแบบต่อเนื่องและอัตโนมัติ (Continuous Delivery)     |
|    [ Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor ]  |
|   * หัวใจ: ทลายกำแพงระหว่าง Dev และ Ops ด้วยวัฒนธรรม, ระบบอัตโนมัติ และเครื่องมือวัดผล |
+-----------------------------------------------------------------------------------+
```

---

## 3. ปัญหาคลาสสิก: The Wall of Confusion (กำแพงแห่งความสับสน)

สาเหตุหลักที่ทำให้องค์กรไอทียุคเก่าล้มเหลว เกิดจาก **"แรงจูงใจที่ขัดแย้งกัน (Conflicting Goals)"**:

```text
                +-----------------------+                    +-----------------------+
                |      Development      |                    |      Operations       |
                |-----------------------|                    |-----------------------|
                | • เป้าหมาย: CHANGE     |    WALL OF         | • เป้าหมาย: STABILITY |
                | • ปล่อยฟีเจอร์ใหม่ไวๆ |   CONFUSION        | • ห้ามระบบล่ม (Uptime)|
                | • วัดผลที่: Delivery  |  ===========>      | • วัดผลที่: 99.99% SLA|
                | • "On my machine OK!" |   โยนงานข้าม       | • กลัวการเปลี่ยนแปลง  |
                +-----------------------+     กำแพง          +-----------------------+
```

### ผลกระทบที่ตามมา:
1. **"It works on my machine!"**: โค้ดรันผ่านบนเครื่องนักพัฒนา แต่พอนำไปรันบน Server จริงกลับพังเพราะ Environment ไม่ตรงกัน (OS, Version, Dependency)
2. **การโยนความผิด (Blame Game)**: Dev โทษว่า Server คอนฟิกไม่ดี ส่วน Ops โทษว่าโค้ดไม่มีคุณภาพ
3. **Big-Bang Deployment**: สะสมการเปลี่ยนแปลงไว้มากๆ แล้ว Deploy ทีเดียวตอนเที่ยงคืนวันเสาร์ ทำให้ความเสี่ยงสูง ระบบมีโอกาสล่ม และแก้ปัญหายาก

---

## 4. DevOps Core Principles (หลักการสำคัญของ DevOps)

### 4.1 The Three Ways (หลัก 3 ประการ จาก The Phoenix Project)
เขียนโดย Gene Kim, Kevin Behr และ George Spafford ซึ่งถือเป็นคัมภีร์หลักของ DevOps:

1. **The First Way: Flow (การไหลของงานจากซ้ายไปขวา)**
   * เร่งความเร็วในการส่งมอบคุณค่าจาก Development -> Operations -> ลูกค้า
   * ลดขนาดของงานที่ส่ง (Small Batch Sizes) แทนที่จะทำก้อนใหญ่
   * ขจัดคอขวด (Remove Bottlenecks) และลดการรอคอยในทุกขั้นตอนด้วยระบบอัตโนมัติ
2. **The Second Way: Feedback Loops (วงจรการป้อนกลับที่รวดเร็วและต่อเนื่อง)**
   * ตรวจจับข้อผิดพลาดให้เร็วที่สุดตามหลัก **Fail Fast, Fix Fast**
   * ระบบแจ้งเตือนจาก Production ต้องวิ่งกลับมายัง Developer แบบ Real-time ผ่าน Alerting และ Observability
3. **The Third Way: Continual Learning & Experimentation (การทดลองและเรียนรู้อย่างต่อเนื่อง)**
   * สร้างวัฒนธรรมที่กล้าทดลองสิ่งใหม่ โดยไม่ต้องกลัวความผิดพลาด
   * ส่งเสริม **Blameless Post-Mortem**: เมื่อระบบล่ม ไม่หาคนผิดมาลงโทษ แต่มุ่งเน้นวิเคราะห์ช่องโหว่ของกระบวนการเพื่อป้องกันไม่ให้เกิดซ้ำ

---

### 4.2 CAMS Model (กรอบความคิด 4 เสาหลัก)
* **C - Culture (วัฒนธรรม):** ความร่วมมือ ความโปร่งใส และความรับผิดชอบร่วมกัน (Shared Ownership)
* **A - Automation (ระบบอัตโนมัติ):** เปลี่ยนงาน Manual ที่ซ้ำซากให้เป็น Pipeline (CI/CD, IaC, Automated Testing)
* **M - Measurement (การวัดผลด้วยข้อมูล):** ตัดสินใจทุกอย่างด้วย Metrics ไม่ใช้ความรู้สึก
* **S - Sharing (การแบ่งปัน):** การแชร์เครื่องมือ ความรู้ และ Post-mortem ร่วมกันทั้งองค์กร

---

### 4.3 DORA Metrics: 4 ตัวชี้วัดระดับโลกของการประเมิน DevOps
DevOps Research and Assessment (DORA ซึ่งปัจจุบันเป็นส่วนหนึ่งของ Google Cloud) ได้กำหนดตัวชี้วัดประสิทธิภาพของทีมพัฒนาซอฟต์แวร์ไว้ 4 ตัว:

| ตัวชี้วัด (Metric) | ความหมาย | ทีมระดับ Elite / High Performer |
| :--- | :--- | :--- |
| **1. Deployment Frequency** | ความถี่ในการ Deploy โค้ดขึ้น Production | วันละหลายครั้ง (On-demand) |
| **2. Lead Time for Changes** | เวลาตั้งแต่เริ่มเขียนโค้ดจนขึ้น Production ได้จริง | น้อยกว่า 1 วัน |
| **3. Change Failure Rate** | อัตราส่วนของการ Deploy ที่ทำให้ระบบมีปัญหา/ล่ม | ต่ำกว่า 5% - 15% |
| **4. Time to Restore Service (MTTR)** | เวลาเฉลี่ยในการกู้ระบบกลับมาเมื่อเกิดเหตุขัดข้อง | น้อยกว่า 1 ชั่วโมง |

---

## 5. ภาพรวม DevOps Toolchain ตลอด 15 สัปดาห์

```text
    [ 1. Plan & Code ] ──────> [ 2. Build & Test ] ──────> [ 3. Release & Package ]
     • Git & GitHub             • GitHub Actions CI         • Docker Container
     • Git Flow & PRs           • Pytest & Flake8           • GHCR / Artifact Registry
             │                                                          │
             ▼                                                          ▼
    [ 6. Monitor & Logs ] <─── [ 5. Operate & Secure ] <─── [ 4. Deploy & Cloud ]
     • Prometheus & Grafana     • DevSecOps (Trivy)         • Google Cloud Run
     • Cloud Logging            • Terraform (IaC)           • Kubernetes (GKE)
```

---

## 6. สิ่งที่ต้องติดตั้งสำหรับการเรียน (Prerequisites Checklist)
เพื่อเตรียมพร้อมสำหรับการทำ Lab ในสัปดาห์นี้และสัปดาห์ถัดไป นิสิตต้องตรวจสอบเครื่องมือดังนี้:
1. **Git CLI (>= 2.40):** ตรวจสอบด้วย `git --version`
2. **Docker Desktop หรือ OrbStack:** ตรวจสอบด้วย `docker --version` และ `docker compose version`
3. **VS Code + Extensions แนะนำ:**
   * Python, Docker, HashiCorp Terraform, GitLens, YAML
4. **Google Cloud SDK (`gcloud` CLI):** ตรวจสอบด้วย `gcloud --version`
5. **GitHub Account:** ผูกสิทธิ์ GitHub Student Developer Pack ด้วยอีเมลสถาบัน `@ku.th`

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดคำกล่าวที่ว่า *"DevOps คือตำแหน่งงานหรือทีมใหม่ที่ตั้งขึ้นมาเพื่อ Deploy โค้ด"* จึงไม่ถูกต้องตามหลักการของ DevOps?
2. การลด Batch Size (เช่น Deploy วันละ 3 ครั้ง แทนที่จะ Deploy เดือนละครั้ง) ช่วยลดความเสี่ยงของระบบในการขึ้น Production ได้อย่างไร?
3. ใน DORA Metrics หากองค์กรหนึ่งมี Deployment Frequency สูงมาก แต่องค์ประกอบ MTTR (Mean Time to Restore) นานเป็นสัปดาห์ ปัญหาน่าจะเกิดจากกระบวนการใด?


---

# Week 02: Version Control System & Git Architecture Internals

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **อธิบายความแตกต่างเชิงสถาปัตยกรรม** ระหว่าง Centralized VCS (เช่น SVN) และ Distributed VCS (Git) ได้
2. **เข้าใจโครงสร้างข้อมูลภายในของ Git (Git Internals)**: Blob, Tree, Commit และ Directed Acyclic Graph (DAG)
3. **วิเคราะห์วงจรชีวิตของไฟล์ใน The Three Trees / States**: Working Directory, Staging Area (Index), และ Git Repository (.git)
4. **ใช้คำสั่ง Git CLI พื้นฐานในระดับลึก** (`status`, `diff`, `log --graph`, `restore`, `reset`, `revert`) ได้อย่างถูกต้องและปลอดภัย
5. **ออกแบบและเขียนไฟล์ `.gitignore`** เพื่อป้องกันการรั่วไหลของไฟล์ Secret, Cache และ Dependency

---

## 2. Centralized VCS vs Distributed VCS

```text
  Centralized VCS (SVN, Perforce)                 Distributed VCS (Git, Mercurial)
  
       [ Central Server ]                              [ Remote Server (GitHub) ]
         /      |      \                                  /         |         \
    Checkout Checkout Checkout                         Clone      Clone      Clone
       /        |        \                               /          |          \
   [Dev A]   [Dev B]   [Dev C]                       [Dev A]     [Dev B]     [Dev C]
                                                 (Full Repo) (Full Repo) (Full Repo)
  
  • ปัญหา: Single Point of Failure              • ข้อดี: ทำงาน Offline ได้ 100%, 
  • ทำงาน Offline ไม่ได้ ถ้า Server ล่ม             ทุกเครื่องมี History ครบถ้วน,
    ทุกคนจะ Commit หรือดูประวัติไม่ได้             มีความยืดหยุ่นและปลอดภัยสูงมาก
```

---

## 3. Git Internals: โครงสร้างข้อมูลภายในของ Git

หลายคนมองว่า Git เป็นระบบบันทึกความต่าง (Delta-based) แต่แท้จริงแล้ว **Git มองข้อมูลเป็นภาพถ่ายของระบบไฟล์ (Snapshot Stream)** ผ่านโครงสร้างแบบ **Content-Addressable Key-Value Store**:

```text
                  +-----------------------------------------+
                  |               Commit Object             |
                  |  Hash: a1b2c3d...                       |
                  |  Tree: 4f5e6d... (Root directory)       |
                  |  Parent: 0f9e8d... (Previous commit)    |
                  |  Author / Committer & Message           |
                  +-----------------------------------------+
                                       │
                                       ▼
                  +-----------------------------------------+
                  |                Tree Object              |
                  |  100644 blob e69de2...  README.md       |
                  |  040000 tree 8a3f12...  src/            |
                  +-----------------------------------------+
                             /                   \
                            ▼                     ▼
                  [ Blob: README.md ]       [ Tree: src/ ]
                  (Raw file contents)             │
                                                  ▼
                                            [ Blob: main.py ]
```

### ชนิดของ Git Objects ในโฟลเดอร์ `.git/objects/`:
1. **Blob (Binary Large Object):** เก็บเนื้อหาของไฟล์ล้วนๆ (ไม่เก็บชื่อไฟล์หรือ permission) มี Key เป็นค่า SHA-1 / SHA-256 Hash ของเนื้อหา
2. **Tree:** ทำหน้าที่เหมือน Directory เก็บรายการชื่อไฟล์, สิทธิ์ (Permission), และชี้ไปยัง Blob หรือ Sub-tree
3. **Commit:** เก็บ Metadata ของการบันทึกงาน (ผู้เขียน, วันเวลา, ข้อความ) และชี้ไปยัง Root Tree พร้อม Parent Commit
4. **Tag / Annotated Tag:** จุดอ้างอิงถาวรที่ตั้งชื่อไว้ เช่น `v1.0.0`

---

## 4. สถาปัตยกรรม 3 ระดับ: The Three States of Git

ก่อนที่การเปลี่ยนแปลงจะกลายเป็นประวัติศาสตร์ถาวรใน Git ข้อมูลจะเคลื่อนที่ผ่าน 3 โซนหลัก:

```text
+-----------------------+     git add      +-----------------------+    git commit     +-----------------------+
|   Working Directory   | ───────────────> |      Staging Area     | ────────────────> |       Repository      |
|    (Sandbox ที่เราแก้)  |                  |        (Index)        |                   |      (.git database)  |
|                       | <─────────────── |                       |                   |                       |
+-----------------------+   git checkout   +-----------------------+                   +-----------------------+
                                  หรือ git restore
```

| สถานะ (State) | ความหมาย | คำสั่งตรวจสอบ |
| :--- | :--- | :--- |
| **Untracked / Modified** | ไฟล์ถูกแก้ไขใน Working Directory แต่ยังไม่ได้นำเข้าคิว | `git status` หรือ `git diff` |
| **Staged** | ไฟล์ถูกจัดเตรียมไว้ใน Index เตรียมพร้อมสำหรับการ Commit | `git diff --staged` |
| **Committed** | ข้อมูลถูกบันทึกเป็น Snapshot ถาวรลงในฐานข้อมูล `.git` เรียบร้อย | `git log --oneline` |

---

## 5. คำสั่งปฏิบัติการที่สำคัญ & การถอดรหัสการทำงาน

### 5.1 การยกเลิกและแก้ไขข้อผิดพลาด (Undo Operations)
* **ยกเลิกการแก้ไขใน Working Directory (ไฟล์ที่ยังไม่ได้ `git add`):**
  ```bash
  git restore <file_name>
  ```
* **นำไฟล์ออกจาก Staging Area กลับมาที่ Working Directory:**
  ```bash
  git restore --staged <file_name>
  ```
* **แก้ไขข้อความ Commit ล่าสุด หรือเติมไฟล์ที่ลืม Add:**
  ```bash
  git commit --amend -m "chore: correct commit message"
  ```
* **ความแตกต่างระหว่าง `reset` และ `revert`:**
  * `git reset --soft <commit>`: เลื่อน HEAD ย้อนหลัง แต่คงโค้ดไว้ใน Staging Area
  * `git reset --hard <commit>`: [ข้อควรระวัง] **อันตราย!** ลบการเปลี่ยนแปลงทั้งหมดทิ้งกลับไปที่จุดนั้น
  * `git revert <commit>`: ปลอดภัยที่สุดสำหรับกิ่งที่ Push ขึ้น Remote แล้ว โดยการสร้าง Commit ใหม่ที่ลบล้างผลลัพธ์ของ Commit เก่า

---

## 6. Best Practices ในการเขียน `.gitignore`

ไฟล์ที่ไม่ควร Commit เข้า Git เด็ดขาด:
1. **Secrets & Environment Variables:** `.env`, `*.pem`, `id_rsa`, `service-account-key.json`
2. **Dependencies & Packages:** `node_modules/`, `venv/`, `__pycache__/`, `.pytest_cache/`
3. **Build Artifacts & Binaries:** `dist/`, `build/`, `*.exe`, `*.pyc`
4. **IDE & OS Metadata:** `.DS_Store`, `Thumbs.db`, `.idea/`, `.vscode/settings.json`

### ตัวอย่าง `.gitignore` มาตรฐานสำหรับโปรเจกต์ Python/DevOps:
```gitignore
# Byte-compiled / optimized files
__pycache__/
*.py[cod]

# Virtual Environment
venv/
.venv/
env/

# Environment Variables & Secrets
.env
.env.local
*.json.key
service-account*.json

# OS specific
.DS_Store
Thumbs.db

# IDE
.idea/
.vscode/
```

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไม Git ถึงสามารถบอกได้ว่าไฟล์สองไฟล์มีเนื้อหาเหมือนกันทุกประการ แม้ว่าจะตั้งชื่อไฟล์ต่างกันและอยู่คนละโฟลเดอร์?
2. หากคุณเผลอ Commit ไฟล์ Secret (`api-key.txt`) แล้วทำการลบไฟล์นั้นใน Commit ถัดไป ข้อมูล Secret นั้นปลอดภัยจริงหรือไม่ และเพราะเหตุใด?
3. อธิบายความแตกต่างของผลลัพธ์ระหว่างคำสั่ง `git diff` ธรรมดา กับ `git diff --staged`


---

# Week 03: Git Branching Strategies, Git Flow & Team Collaboration

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจกลไกของ Git Branch:** อธิบายได้ว่าแท้จริงแล้ว Branch ใน Git เป็นเพียงตัวชี้ (41-byte pointer) ไม่ใช่การก๊อปปี้ไฟล์
2. **เปรียบเทียบกลยุทธ์การแตกกิ่ง (Branching Strategies):** ระหว่าง Git Flow, GitHub Flow และ Trunk-based Development พร้อมเลือกใช้ให้เหมาะกับบริบท
3. **วิเคราะห์ความแตกต่างระหว่าง Git Merge และ Git Rebase** (Fast-Forward, 3-Way Merge, Linear History)
4. **แก้ไข Merge Conflicts** ได้อย่างเป็นระบบและปลอดภัย
5. **สร้างวัฒนธรรม Code Review ที่มีประสิทธิภาพ** ผ่าน Pull Requests (PRs), Conventional Commits และ Branch Protection Rules

---

## 2. Anatomy of a Git Branch (เบื้องหลังกลไกของ Branch)

ในระบบ VCS ยุคเก่า การแตก Branch คือการก๊อปปี้โฟลเดอร์โปรเจกต์ทั้งหมด (หนักและช้า) 
แต่ใน Git **Branch เป็นเพียงไฟล์ Text ขนาด 41 bytes** ใน `.git/refs/heads/<branch-name>` ที่เก็บค่า Commit SHA-1 40 ตัวอักษรบวกกับ newline 1 ตัว:

```text
               Commit C1 <─── Commit C2 <─── Commit C3  [main]
                                               ▲
                                               │
                                             [HEAD]  (ชี้ว่าเรากำลังยืนอยู่ที่ branch ไหน)

  เมื่อสั่ง: git branch feature-login
  ผลลัพธ์: สร้างไฟล์ .git/refs/heads/feature-login ที่ชี้ไปที่ C3 (ยังไม่มีการก๊อปปี้โค้ดใดๆ)

               Commit C1 <─── Commit C2 <─── Commit C3  [main]
                                               ▲
                                               ├── [feature-login]
                                               └── [HEAD]
```

---

## 3. Branching Strategies Comparison (เปรียบเทียบกลยุทธ์การแตกกิ่ง)

```text
1. Git Flow (แบบดั้งเดิม: เหมาะกับซอฟต์แวร์ที่ปล่อยเป็นรอบเวอร์ชัน เช่น Mobile App / Desktop Software)
   main ───────●───────────────────────────●─────────────────── (Production Releases)
                \                         /
   develop ──────●───●───────●───────────●───────────────────── (Integration)
                      \     /
   feature ────────────●───●                                   (Feature work)

2. Trunk-Based Development (แนวทางของ DevOps / CI/CD ยุคใหม่: เหมาะกับ Web App / Microservices)
   main (Trunk) ───●───────●───────●───────●───────●───────●─── (Always Deployable!)
                    \     / \     / \     /
   short-lived branch●───●   ●───●   ●───●                     (อายุไม่เกิน 1 - 2 วัน)
```

| กลยุทธ์ (Strategy) | วงจรชีวิตของ Branch | ข้อดี | ข้อจำกัด |
| :--- | :--- | :--- | :--- |
| **Git Flow** | ยาวนาน (สัปดาห์/เดือน) มีกิ่ง `develop`, `release`, `hotfix` | ควบคุม Release แน่นหนา | เกิด Merge Hell บ่อย, ไม่เอื้อต่อการทำ Continuous Delivery |
| **GitHub Flow** | สั้น (แตกจาก `main` -> ทำเสร็จเปิด PR -> Merge เข้า `main`) | เรียบง่าย ไม่ซับซ้อน | ต้องมี Automated Tests (CI) ที่เข้มแข็งมาก |
| **Trunk-Based Development** | สั้นมาก (ชั่วโมง/วันเดียว) ทุกคน Merge เข้ากิ่งหลักบ่อยๆ | ป้องกัน Merge Conflicts, ส่งมอบคุณค่าได้เร็วที่สุด | ต้องใช้ Feature Flags ควบคุมการเปิดปิดฟีเจอร์ที่ยังไม่เสร็จ |

---

## 4. Merge vs Rebase (การรวมกิ่งโค้ด)

```text
สถานการณ์เริ่มต้น:
          (feature) C3 ─── C4
                   /
   C1 ─── C2 ─────● 
                  \
            (main) C5

-------------------------------------------------------------------------------------
1. git merge feature (สร้าง Merge Commit ใหม่ เชื่อมโยงประวัติศาสตร์จริง):
          (feature) C3 ─── C4 ──────┐
                   /                ▼
   C1 ─── C2 ─────● ──────── C5 ─── C6 (Merge Commit) [main]

2. git rebase main (ย้ายฐานของ feature ไปต่อท้าย main ให้ประวัติเป็นเส้นตรง):
   C1 ─── C2 ─── C5 ─── C3' ─── C4' (feature)
   • ข้อควรระวัง: [ข้อควรระวัง] ห้าม Rebase กิ่งสาธารณะ (Public/Shared Branch) ที่ผู้อื่นใช้งานร่วมกันเด็ดขาด!
```

---

## 5. การรับมือและแก้ไข Merge Conflicts

Merge Conflict จะเกิดขึ้นเมื่อ **สองกิ่งมีการแก้ไข "ไฟล์เดียวกันในบรรทัดเดียวกัน"**:

```text
<<<<<<< HEAD (โค้ดในกิ่งปัจจุบันของเรา เช่น main)
def get_user_status(user_id):
    return "active_verified"
=======
def get_user_status(user_id):
    return "active"
>>>>>>> feature-auth (โค้ดจากกิ่งที่เรากำลังดึงเข้ามารวม)
```

### ขั้นตอนการแก้ปัญหาอย่างมืออาชีพ:
1. ตรวจสอบไฟล์ที่มีปัญหาด้วย `git status`
2. เปิดไฟล์ใน VS Code แล้วเลือกว่าจะ:
   * *Accept Current Change* (ใช้ของกิ่งปัจจุบัน)
   * *Accept Incoming Change* (ใช้ของกิ่งที่ดึงเข้ามา)
   * *Accept Both Changes* หรือเขียนรวมกันใหม่
3. ลบสัญลักษณ์ `<<<<<<<`, `=======`, `>>>>>>>` ออกให้หมด
4. บันทึกและทดสอบรันโค้ดว่าไม่พัง
5. สั่ง `git add <file>` และ `git commit` เพื่อจบการ Merge

---

## 6. Conventional Commits มาตรฐานการเขียน Commit Message

การเขียนข้อความ Commit ที่เป็นมาตรฐานช่วยให้สร้าง Changelog อัตโนมัติและอ่านประวัติได้ง่าย:

```text
<type>(<scope>): <subject>

[optional body]

[optional footer(s)]
```

### Type ที่นิยมใช้:
* `feat`: เพิ่มฟีเจอร์ใหม่ให้กับผู้ใช้ (เช่น `feat(auth): add google oauth2 login`)
* `fix`: แก้ไขบั๊ก (เช่น `fix(api): resolve null pointer exception in payment flow`)
* `docs`: ปรับปรุงเฉพาะเอกสาร (เช่น `docs: update installation guide in readme`)
* `refactor`: ปรับปรุงโครงสร้างโค้ดโดยไม่เปลี่ยนพฤติกรรมการทำงาน
* `test`: เพิ่มหรือปรับปรุง Unit Tests / Integration Tests
* `chore`: งานจิปาถะ เช่น อัปเดต dependencies หรือ build tools

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดทีมที่ใช้แนวทาง DevOps สมัยใหม่จึงพยายามหลีกเลี่ยงการมี Long-lived Feature Branches (กิ่งที่เปิดค้างไว้นานนับเดือน)?
2. หากคุณต้องการรวมโค้ดจากกิ่ง `feature` เข้า `main` โดยอยากให้ Git History เรียงต่อกันเป็นเส้นตรงสวยงาม ควรเลือกใช้คำสั่งใด และมีข้อควรระวังอย่างไร?
3. ใน GitHub การตั้งค่า "Branch Protection Rules" ให้กับกิ่ง `main` ช่วยลดความเสี่ยงในการส่งมอบซอฟต์แวร์ได้อย่างไรบ้าง?


---

# Week 04: Containerization Essentials & Docker Internals

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **อธิบายความแตกต่างเชิงสถาปัตยกรรม** ระหว่าง Virtual Machines (Hypervisor) และ Containers (Shared OS Kernel) ได้อย่างลึกซึ้ง
2. **เข้าใจกลไกเบื้องหลังของ Linux Kernel:** Namespaces (การแยกมุมมองของ Process) และ Control Groups (cgroups: การจำกัดทรัพยากร)
3. **เข้าใจโครงสร้างของ Docker Engine:** Docker CLI, dockerd Daemon, containerd, runc และ OCI Specifications
4. **วิเคราะห์ระบบจัดเก็บไฟล์แบบ Union File System (OverlayFS)** และกลไก Layer Caching
5. **เขียน Dockerfile ตามมาตรฐานระดับ Production:** การเลือก Base Image, Multi-stage Builds, การรันด้วย Non-root User และการลดขนาด Image

---

## 2. Virtual Machines vs Containers

```text
       Virtual Machines (Heavyweight)                    Containers (Lightweight)
       
  +---------------------------------------+      +---------------------------------------+
  | App A (v1)   | App B (v2)   | App C   |      | App A (v1)   | App B (v2)   | App C   |
  | Bins / Libs  | Bins / Libs  | Bins/Libs|     | Bins / Libs  | Bins / Libs  | Bins/Libs|
  +--------------+--------------+---------+      +--------------+--------------+---------+
  | Guest OS     | Guest OS     | Guest OS|      |        Container Engine (Docker)      |
  | (Full Linux) | (Full Linux) | (Windows|      +---------------------------------------+
  +---------------------------------------+      |       Host OS Kernel (Shared Linux)   |
  |          Hypervisor (Type 1 / 2)      |      +---------------------------------------+
  +---------------------------------------+      |          Physical Hardware            |
  |          Physical Hardware            |      +---------------------------------------+
  +---------------------------------------+      
  • บูตระดับนาที, ขนาดหลัก GBs, เปลือง RAM         • สตาร์ตระดับวินาที/มิลลิวินาที, ขนาดหลัก MBs
```

| มิติการเปรียบเทียบ | Virtual Machines (VM) | Containers (Docker) |
| :--- | :--- | :--- |
| **ระดับการแยก (Isolation)** | ฮาร์ดแวร์จำลอง (Hardware-level Virtualization) | โปรเซสในระบบปฏิบัติการ (OS-level Isolation) |
| **ระบบปฏิบัติการ (Kernel)** | แต่ละ VM มี Kernel ของตัวเองโดยสมบูรณ์ | ทุก Container ใช้ Kernel ร่วมกับ Host OS |
| **ความเร็วในการสตาร์ต** | หลายนาที (ต้องบูต OS เต็มรูปแบบ) | เสี้ยววินาที (เป็นเพียง Process ธรรมดาบน Host) |
| **การใช้ทรัพยากร** | หนัก กิน RAM และ Disk คงที่ตามที่จองไว้ | เบา กิน CPU/RAM ตามปริมาณการใช้งานจริง |

---

## 3. เบื้องหลังความลับของ Linux: อะไรทำให้เกิด Container?

Container ไม่ใช่ "กล่องจำลองฮาร์ดแวร์" แต่คือ **"Process ปกติบน Linux ที่ถูกสวมแว่นตาพิเศษและถูกจำกัดขอบเขต"** ผ่าน 2 กลไกหลักของ Linux Kernel:

### 3.1 Linux Namespaces (การแยกมุมมอง - "สิ่งที่มองเห็น")
Namespaces ทำหน้าที่แบ่งแยกมุมมองระบบของโปรเซส ให้คิดว่าตัวเองอยู่คนเดียวในเครื่อง:
* **PID (Process ID):** ทำให้โปรเซสหลักใน Container เห็นตัวเองเป็น PID 1 เสมอ (แม้บน Host จะเป็น PID 54321)
* **NET (Network):** ให้ Container มี Network Interface, IP Address, และ Port ของตนเอง
* **MNT (Mount):** ให้ Container มองเห็นเฉพาะ Root File System ที่ตัวเองได้รับแจก
* **UTS (Host & Domain name):** กำหนด Hostname เฉพาะของ Container ได้
* **IPC (Inter-Process Communication):** แยกหน่วยความจำร่วมและคิวข้อความ
* **USER (User IDs):** ให้ผู้ใช้ใน Container เป็น root (UID 0) แต่บน Host จริงเป็นผู้ใช้ธรรมดาที่ไม่มีสิทธิ์ทำลายระบบ

### 3.2 Control Groups (cgroups - "ปริมาณทรัพยากรที่ใช้ได้")
cgroups ทำหน้าที่ควบคุมและจำกัดการบริโภคทรัพยากร ไม่ให้ Container ใดทำเครื่อง Host ค้าง:
* **CPU:** เช่น จำกัดให้ใช้ได้ไม่เกิน 1.5 คอร์ (`--cpus="1.5"`)
* **Memory:** เช่น จำกัด RAM ไว้ไม่เกิน 512 MB (`--memory="512m"`) หากใช้เกินระบบจะสั่ง OOMKilled (Out of Memory Killed) ทันที
* **Block I/O & Network Bandwidth:** จำกัดความเร็วในการอ่านเขียนดิสก์

---

## 4. Image Layers & Union File System (OverlayFS)

Docker Image ประกอบด้วย **Read-Only Layers ซ้อนกันเป็นชั้นๆ**:

```text
  +-------------------------------------------------------------+
  | [Container Layer] Read-Write Layer (ชั่วคราว: หายไปเมื่อลบ Container)| ⬅ เขียนตรงนี้
  +-------------------------------------------------------------+
  | [Image Layer 4] CMD ["uvicorn", "main:app", ...]  (Read-Only)|
  | [Image Layer 3] COPY . /app                       (Read-Only)|
  | [Image Layer 2] RUN pip install -r requirements   (Read-Only)|
  | [Image Layer 1] FROM python:3.11-slim             (Read-Only)|
  +-------------------------------------------------------------+
```

* **Copy-on-Write (CoW):** เมื่อ Container ต้องการแก้ไฟล์ใน Image ระบบจะก๊อปปี้ไฟล์นั้นขึ้นมาไว้ใน Container Read-Write Layer ด้านบนสุดก่อนแก้ไข ทำให้ Base Image ด้านล่างไม่มีวันเสียหาย
* **Layer Caching:** หากโค้ดในโปรเจกต์เปลี่ยน แต่ `requirements.txt` ไม่ได้เปลี่ยน Docker จะหยิบแคชของ Layer 1 และ 2 มาใช้ทันที ทำให้ Build เสร็จในเวลาไม่กี่วินาที

---

## 5. เจาะลึกคำสั่งใน Dockerfile & Best Practices

### 5.1 เปรียบเทียบคำสั่งที่คนสับสนบ่อย:
* **`COPY` vs `ADD`:** 
  * แนะนำให้ใช้ **`COPY`** เสมอ เพราะเป็นการคัดลอกไฟล์ตรงไปตรงมา
  * `ADD` มีความสามารถพิเศษในการคลายไฟล์ `.tar.gz` อัตโนมัติและดึงไฟล์จาก URL ทางไกลได้ ซึ่งอาจทำให้เกิดความเสี่ยงด้านความปลอดภัย
* **`CMD` vs `ENTRYPOINT`:**
  * `ENTRYPOINT`: ระบุคำสั่งหลักที่ **ต้องรันเสมอ** (เปลี่ยนแปลงยาก)
  * `CMD`: ระบุอาร์กิวเมนต์เริ่มต้นที่สามารถ **ถูก Override แทนที่ได้ง่าย** เมื่อสั่ง `docker run <image> <arguments>`

---

### 5.2 ตัวอย่าง Dockerfile ระดับ Production (Multi-Stage Build + Non-Root User)

```dockerfile
# -------------------------------------------------------------
# Stage 1: Build & Dependencies
# -------------------------------------------------------------
FROM python:3.11-slim AS builder

WORKDIR /build

# ติดตั้ง Compiler ชั่วคราวสำหรับการ Compile library C/C++
RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# ติดตั้ง Packages ไปไว้ในโฟลเดอร์ลอย เพื่อก๊อปปี้ไป Stage ถัดไป
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# -------------------------------------------------------------
# Stage 2: Production Runtime (Clean & Lean)
# -------------------------------------------------------------
FROM python:3.11-slim AS runner

WORKDIR /app

# สร้าง Non-root User เพื่อความปลอดภัย (ห้ามรันด้วย root ใน Production!)
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# ดึงเฉพาะ Python Libraries ที่ compile เสร็จแล้วมาจาก Stage Builder
COPY --from=builder /install /usr/local

# คัดลอกเฉพาะ Source Code เข้ามา
COPY --chown=appuser:appgroup src/ /app/src/

# สลับไปใช้ Non-root user
USER appuser

EXPOSE 8080

CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมการวางคำสั่ง `COPY requirements.txt .` และ `RUN pip install ...` ไว้ก่อนคำสั่ง `COPY src/ .` ใน Dockerfile ถึงช่วยประหยัดเวลาในการ Build ได้มหาศาล?
2. หากสั่งรันโปรแกรมใน Container โดยไม่ระบุ `USER` ใดๆ โปรแกรมนั้นจะรันด้วยสิทธิ์อะไร และมีความเสี่ยงด้าน Security อย่างไร?
3. อธิบายความสัมพันธ์และหน้าที่ของ `dockerd`, `containerd`, และ `runc` ในสถาปัตยกรรมของ Docker Engine ยุคใหม่


---

# Week 05: Multi-Container Orchestration with Docker Compose

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจสถาปัตยกรรม Multi-Tier System:** การประกอบร่างระหว่าง Web/API, Database (PostgreSQL) และ In-memory Cache (Redis)
2. **เข้าใจกลไก Docker Networking & Service Discovery:** การทำงานของ Internal DNS ภายใน User-Defined Bridge Network
3. **วิเคราะห์ความแตกต่างของ Storage Persistence:** ระหว่าง Named Volumes (สำหรับ Database) และ Bind Mounts (สำหรับ Live Code Reload)
4. **จัดการลำดับการสตาร์ตระบบด้วย Healthchecks & `depends_on` condition**
5. **เขียนและจัดการไฟล์ `docker-compose.yml` ระดับมาตรฐานอุตสาหกรรม** พร้อมบริหาร Environment Variables ได้อย่างปลอดภัย

---

## 2. Multi-Tier Architecture & Docker Networking

เมื่อแอปพลิเคชันมีความซับซ้อน เราไม่ควรยัดทุกอย่างลงใน Container เดียว (Single Container Anti-Pattern) แต่ควรแยกหน้าที่ตามหลัก **Single Responsibility Principle**:

```text
                               +-------------------------------------------------------+
                               |            Docker User-Defined Bridge Network         |
                               |                                                       |
  [ External Client / Browser ]|   +--------------------+     +---------------------+  |
               │               |   |   api-service      |     |     db-service      |  |
               │ :8080         |   | (FastAPI App)      | ──> | (PostgreSQL 16)     |  |
               └───────────────┼──>| Port 8080:8000     |     | Internal Port: 5432 |  |
                               |   +--------------------+     +---------------------+  |
                               |             │                           │             |
                               |             ▼                           ▼             |
                               |    [ Bind Mount: ./src ]       [ Named Volume: db_data]
                               +-------------------------------------------------------+
```

### กลไก Service Discovery & Embedded DNS:
* Docker Engine มี **Embedded DNS Server** อยู่ที่ IP `127.0.0.11`
* แต่ละ Service สามารถเรียกหากันด้วย **"ชื่อ Service (Service Name)"** ได้โดยตรง เช่น ในโค้ด FastAPI สามารถต่อ Database ได้ด้วย Hostname:
  ```python
  DATABASE_URL = "postgresql://user:pass@db-service:5432/appdb"
  ```
* **ความปลอดภัย:** Service ฐานข้อมูล (`db-service`) **ไม่ต้องเปิด Port สู่โลกภายนอก (Expose to Host)** แต่สามารถคุยกับ `api-service` ได้อย่างปลอดภัยภายในวง Network เดียวกัน

---

## 3. Data Persistence: Named Volumes vs Bind Mounts

Container โดยธรรมชาติเป็น **Stateless & Ephemeral** (ข้อมูลใน Container Layer จะหายไปทันทีเมื่อสั่งลบ Container) จึงต้องใช้ระบบ Mount ภายนอก:

```text
1. Bind Mount (ผูกกับ Path บน Host โดยตรง):
   Host Directory:  /Users/dev/my-project/src/  <═════>  Container: /app/src/
   • วัตถุประสงค์: เหมาะสำหรับ Local Development (เมื่อเราแก้โค้ดใน VS Code ฝั่ง Container จะ Hot-Reload ทันที)

2. Named Volume (ให้ Docker จัดการ Storage ให้ในพื้นที่เฉพาะ):
   Docker Managed Storage:  /var/lib/docker/volumes/db_data/  <═════>  Container: /var/lib/postgresql/data/
   • วัตถุประสงค์: เหมาะสำหรับ Production Database (ความเร็วสูง, ปลอดภัย, ข้อมูลไม่หายเมื่อสั่ง docker compose down)
```

---

## 4. การจัดการ Startup Dependency & Healthchecks

ปัญหาคลาสสิกของ Docker Compose คือ: **"API สตาร์ตเร็วกว่า Database ทำให้ API พัง (Crash-loop) เพราะต่อฐานข้อมูลไม่ติด"**

การใช้ `depends_on: [db]` แบบธรรมดาเพียงแค่รอให้ Container `db` เริ่มรัน แต่ **ไม่ได้รอให้ PostgreSQL พร้อมรับการเชื่อมต่อจริง**

### วิธีแก้ปัญหาด้วย Healthcheck & `service_healthy`:
```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: devops_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: secretpassword
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d devops_db"]
      interval: 5s
      timeout: 5s
      retries: 5

  api:
    build: .
    ports:
      - "8080:8000"
    depends_on:
      db:
        condition: service_healthy  #  รอจนกระทั่ง db ผ่าน Healthcheck ก่อนจึงจะเริ่มรัน api!
```

---

## 5. โครงสร้างไฟล์ `docker-compose.yml` สมบูรณ์

```yaml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: devops-fastapi-app
    restart: unless-stopped
    ports:
      - "8080:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:${DB_PASSWORD}@db:5432/devops_db
      - ENVIRONMENT=development
    volumes:
      - ./src:/app/src:ro  # Read-only bind mount สำหรับ hot-reload
    depends_on:
      db:
        condition: service_healthy
    networks:
      - app-network

  db:
    image: postgres:16-alpine
    container_name: devops-postgres-db
    restart: always
    environment:
      - POSTGRES_DB=devops_db
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks:
      - app-network

volumes:
  db_data:
    name: devops_postgres_data

networks:
  app-network:
    name: devops_internal_network
    driver: bridge
```

---

## 6. คำสั่ง Docker Compose ที่ใช้ในชีวิตจริง

| คำสั่ง | คำอธิบาย |
| :--- | :--- |
| `docker compose up -d` | สตาร์ตทุก Services ในฉากหลัง (Detached Mode) |
| `docker compose up --build` | บังคับ Rebuild Image ใหม่ก่อนสตาร์ต (ใช้เมื่อแก้ Dockerfile) |
| `docker compose down -v` | หยุดและลบ Containers, Networks และ Volumes (`-v` ลบข้อมูลใน Volume ด้วย) |
| `docker compose logs -f api` | สตรีมดู Log แบบ Real-time เฉพาะของ Service `api` |
| `docker compose ps` | แสดงสถานะและ Health status ของทุก Containers ในระบบ |
| `docker compose exec api sh` | เปิด Interactive Shell เข้าไปใน Container ที่กำลังรันอยู่ |

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมเราจึงไม่ควรระบุ `ports: - "5432:5432"` ให้กับ Service ฐานข้อมูล หากมีเพียง Service ภายใน Network เดียวกันเท่านั้นที่ต้องเชื่อมต่อกับมัน?
2. อธิบายความแตกต่างระหว่างคำสั่ง `docker compose down` ธรรมดา กับ `docker compose down -v`?
3. หาก Service A และ Service B อยู่ในไฟล์ `docker-compose.yml` เดียวกัน แต่อยู่คนละ `networks` ที่ไม่มีจุดเชื่อมกัน ทั้งสอง Service จะสามารถสื่อสารกันผ่าน Service Name ได้หรือไม่?


---

# Week 06: Continuous Integration (CI) with GitHub Actions

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจหลักการและวงจรชีวิตของ Continuous Integration (CI):** การรวมโค้ดบ่อยๆ ร่วมกับการทดสอบและตรวจคุณภาพอัตโนมัติ
2. **เข้าใจโครงสร้างสถาปัตยกรรมของ GitHub Actions:** Workflows, Events, Jobs, Steps, Actions และ Runners
3. **กำหนด Trigger Events ได้อย่างแม่นยำ:** `push`, `pull_request`, `schedule (cron)`, `workflow_dispatch` พร้อมการกรอง Paths และ Branches
4. **เขียน CI Workflow สำหรับ Python/FastAPI:** รัน Code Linter (Flake8), Formatting (Black), และ Automated Tests (Pytest)
5. **เพิ่มประสิทธิภาพของ Pipeline ด้วย Matrix Strategy และ Dependency Caching**
6. **ตั้งค่า Branch Protection Rules** เพื่อการันตีว่าโค้ดที่ Test ไม่ผ่านจะไม่มีวันถูก Merge เข้าสู่กิ่ง `main`

---

## 2. Continuous Integration (CI) Philosophy

Continuous Integration ไม่ใช่แค่ "การเขียนสคริปต์รันเทส" แต่เป็น **"วินัยในการพัฒนาซอฟต์แวร์"** ที่สมาชิกในทีมผสานโค้ดเข้าสู่กิ่งหลัก (Trunk/Main) วันละหลายครั้ง โดยทุกการรวมโค้ดจะถูกตรวจสอบด้วยระบบอัตโนมัติทันที:

```text
  [ Developer Machine ]
        │ git push
        ▼
  [ GitHub Repository ]
        │ Trigger Event (e.g., Pull Request opened)
        ▼
  +─────────────────────────────────────────────────────────────+
  |              GitHub Actions CI Pipeline Runner              |
  |                                                             |
  |  1. Checkout Code -> 2. Setup Runtime -> 3. Cache Restore   |
  |                                                             |
  |  4. Code Quality Check (Lint & Format Check: flake8)        |
  |      ├─ [ไม่ผ่าน] Fail? ──> แจ้งเตือน Developer ทันที (Block PR)   |
  |      └─ [ผ่าน] Pass                                             |
  |                                                             |
  |  5. Run Automated Tests (pytest with Test Coverage)         |
  |      ├─ [ไม่ผ่าน] Fail? ──> Fail Fast! บันทึก Error Log            |
  |      └─ [ผ่าน] Pass                                             |
  |                                                             |
  |  6. Build Test (Container Build Verification)               |
  |                                                             |
  +─────────────────────────────────────────────────────────────+
        │ Status Check: SUCCESS [ผ่าน]
        ▼
  [ Allow Merge to Main Branch & Ready for Deployment ]
```

---

## 3. สถาปัตยกรรมของ GitHub Actions (Anatomy of GitHub Actions)

```text
  +-----------------------------------------------------------------------------------+
  | WORKFLOW (ไฟล์ .github/workflows/*.yml)                                           |
  |                                                                                   |
  |  EVENT: on: [push, pull_request]                                                  |
  |                                                                                   |
  |  +---------------------------------------+  +-----------------------------------+ |
  |  | JOB 1: lint-and-test                  |  | JOB 2: build-docker (needs: test) | |
  |  | Runner: runs-on: ubuntu-latest        |  | Runner: runs-on: ubuntu-latest    | |
  |  |                                       |  |                                   | |
  |  |   Step 1: uses: actions/checkout@v4   |  |   Step 1: uses: actions/checkout  | |
  |  |   Step 2: uses: actions/setup-python  |  |   Step 2: run: docker build .     | |
  |  |   Step 3: run: pip install ...        |  +-----------------------------------+ |
  |  |   Step 4: run: pytest                 |                                        |
  |  +---------------------------------------+                                        |
  +-----------------------------------------------------------------------------------+
```

### องค์ประกอบหลัก:
1. **Workflow:** กระบวนการอัตโนมัติที่นิยามไว้ในไฟล์ YAML จัดเก็บในโฟลเดอร์ `.github/workflows/`
2. **Event:** เหตุการณ์ที่ใช้กระตุ้นให้ Workflow เริ่มทำงาน เช่น มีคน Push โค้ด, เปิด PR หรือตามเวลา Cron
3. **Job:** กลุ่มของขั้นตอน (Steps) ที่ทำงานบน **Runner เครื่องเดียวกัน** (โดย Default แต่ละ Job จะรันขนานกัน Parallel เว้นแต่จะระบุ `needs: [job_name]`)
4. **Step:** คำสั่งย่อยที่รันเรียงตามลำดับ อาจเป็น Shell Script (`run: ...`) หรือ Action สำเร็จรูป (`uses: ...`)
5. **Runner:** เครื่อง Server Virtual Machine (เช่น `ubuntu-latest`, `windows-latest`, `macos-latest`) ที่ GitHub จัดเตรียมไว้ให้รันโค้ดชั่วคราว

---

## 4. เคล็ดลับการเพิ่มความเร็ว: Matrix Builds & Caching

### 4.1 Dependency Caching
โดยปกติ Runner จะเป็นเครื่องใหม่เอี่ยมทุกครั้ง ทำให้ต้องดาวน์โหลด `pip install` ใหม่หมดทุกรอบ ซึ่งเสียเวลา การเปิดใช้ Cache จะช่วยจำและโหลดไลบรารีเก่ามาใช้ทันที:
```yaml
- name: Set up Python with Cache
  uses: actions/setup-python@v5
  with:
    python-version: "3.11"
    cache: "pip" #  แคชโฟลเดอร์ pip ตาม hash ของ requirements.txt อัตโนมัติ!
```

### 4.2 Matrix Strategy (การทดสอบแบบหลายเวอร์ชันพร้อมกัน)
ช่วยให้เทสโค้ดบนหลายเวอร์ชันของ Python หรือหลาย OS ขนานกันในคราวเดียว:
```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
```

---

## 5. ตัวอย่างไฟล์ CI Workflow สมบูรณ์ (`.github/workflows/ci.yml`)

```yaml
name: Continuous Integration (CI)

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  quality-check:
    name: Code Quality & Unit Tests
    runs-on: ubuntu-latest

    steps:
      - name: 1. Checkout Source Code
        uses: actions/checkout@v4

      - name: 2. Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"

      - name: 3. Install Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r sample-app/requirements.txt
          pip install flake8 pytest pytest-cov

      - name: 4. Lint with Flake8 (Static Code Analysis)
        run: |
          # ตรวจจับข้อผิดพลาดระดับไวยากรณ์ (Syntax errors)
          flake8 sample-app/ --count --select=E9,F63,F7,F82 --show-source --statistics
          # ตรวจความเรียบร้อยตามมาตรฐาน PEP8
          flake8 sample-app/ --count --max-complexity=10 --max-line-length=127 --statistics

      - name: 5. Run Automated Unit Tests (Pytest)
        working-directory: sample-app
        run: |
          pytest tests/ -v --cov=src --cov-report=term-missing

      - name: 6. Verify Docker Build
        run: |
          docker build -t test-image:ci sample-app/
```

---

## 6. การบังคับใช้ Branch Protection Rules

การมี CI จะไร้ประโยชน์ทันทีหากนักพัฒนายังสามารถกด `git push origin main` ข้ามการทดสอบได้:

### Checklist การตั้งค่าบน GitHub:
1. ไปที่ **Settings -> Branches -> Add branch protection rule**
2. ระบุ Branch pattern: `main`
3. ติ๊กถูกที่:
   * **`[x] Require a pull request before merging`** (ห้าม Push เข้า main ตรงๆ)
   * **`[x] Require status checks to pass before merging`** (ต้องผ่าน CI ก่อน)
   * เลือก Status Check: `Code Quality & Unit Tests`
   * **`[x] Require branches to be up to date before merging`**

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดแต่ละ Job ใน GitHub Actions ถึงไม่สามารถแชร์ไฟล์ที่สร้างขึ้นระหว่างกันผ่านระบบไฟล์ในเครื่องได้โดยตรง (ทำไมต้องใช้ `actions/upload-artifact`)?
2. หากมี Pull Request เปิดเข้ามา แล้วขั้นตอน Linting ผ่าน แต่ Unit Test พังไป 1 เคส ระบบจะอนุญาตให้ Merge โค้ดได้หรือไม่ หากตั้ง Branch Protection ไว้?
3. Event `on: push` กับ `on: pull_request` ทำงานแตกต่างกันอย่างไรในมุมมองของการทดสอบโค้ดก่อนการรวมกิ่ง?


---

# Week 07: Automated Container Build & Package Registry (GHCR & Artifact Registry)

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจบทบาทของ Container Registry:** เปรียบเทียบระหว่าง Docker Hub, GitHub Container Registry (GHCR) และ Google Artifact Registry (GAR)
2. **เข้าใจกลไกการยืนยันตัวตนแบบปลอดภัย:** การใช้ `GITHUB_TOKEN` อัตโนมัติใน GitHub Actions โดยไม่ต้องใช้รหัสผ่านส่วนตัว
3. **ใช้พลังของ Docker Buildx & BuildKit:** การคอมไพล์ Image รองรับสถาปัตยกรรมแบบ Multi-Platform (`linux/amd64` และ `linux/arm64`)
4. **ออกแบบกลยุทธ์การตั้ง Image Tags (Tagging Strategy):** Semantic Versioning (`v1.0.0`), Git Commit SHA (`sha-abc1234`), และเข้าใจว่าทำไม `:latest` จึงเป็น Anti-pattern ใน Production
5. **เขียน GitHub Actions Workflow เพื่อ Build และ Push Container Image ขึ้น Registry อัตโนมัติเมื่อ Merge โค้ด**

---

## 2. Container Registries Comparison

Container Registry คือคลังจัดเก็บและแจกจ่าย OCI Container Images:

```text
  +---------------------------------------------------------------------------------+
  |                       Developer / CI Pipeline (Producer)                        |
  +---------------------------------------------------------------------------------+
                                      │ docker push
                                      ▼
  +─────────────────────────────────────────────────────────────────────────────────+
  |                             CONTAINER REGISTRY                                  |
  |                                                                                 |
  |  • GitHub Packages (GHCR): ghcr.io/<org>/<app> (ฟรีสำหรับ Public, ผูกกับ Repo)    |
  |  • Google Artifact Registry: <region>-docker.pkg.dev/<project>/<repo>/<app>     |
  |  • Docker Hub: docker.io/<user>/<app>                                           |
  +─────────────────────────────────────────────────────────────────────────────────+
                                      │ docker pull
                                      ▼
  +---------------------------------------------------------------------------------+
  |                     Production Cluster / Cloud Run (Consumer)                   |
  +---------------------------------------------------------------------------------+
```

---

## 3. กลยุทธ์การตั้ง Image Tag (Tagging Strategy)

หนึ่งในข้อผิดพลาดร้ายแรงที่สุดในวงการ DevOps คือการใช้ **`:latest`** บนระบบ Production!

### ทำไม `:latest` จึงเป็น Anti-pattern ใน Production?
1. **ไม่สามารถทำซ้ำได้ (Non-deterministic):** คำว่า `:latest` เป็นเพียง Pointer ที่เปลี่ยนค่าได้ตลอดเวลา วันนี้รันได้ พรุ่งนี้อาจพัง
2. **Rollback ไม่ได้:** หากเกิดข้อผิดพลาด คุณไม่รู้ว่าเวอร์ชันก่อนหน้าคือโค้ดชุดไหน
3. **Container Engine Caching:** บางระบบจะไม่ดึง Image ใหม่ถ้าพบว่ามีชื่อ `:latest` อยู่ในเครื่องแล้ว

### กลยุทธ์การตั้ง Tag ที่แนะนำในระดับสากล:
```text
  1. Git Commit SHA: ghcr.io/my-org/my-app:sha-7b3f9a1
     • จุดเด่น: ตรวจสอบย้อนกลับ (Traceability) ได้ 100% ว่า Image นี้สร้างมาจาก Commit ไหน

  2. Semantic Version: ghcr.io/my-org/my-app:v1.2.0 (และ v1.2, v1)
     • จุดเด่น: ใช้งานง่าย ชัดเจนสำหรับ Production Release

  3. Branch Name: ghcr.io/my-org/my-app:main หรือ staging
     • จุดเด่น: สำหรับใช้ทดสอบใน Non-production environments
```

---

## 4. Docker Buildx & Multi-Platform Architecture

ปัจจุบัน Developer มักใช้เครื่อง Apple Silicon (ชิป ARM64 เช่น M1/M2/M3) แต่เซิร์ฟเวอร์บน Cloud ส่วนใหญ่เป็นชิป Intel/AMD (x86_64 หรือ AMD64)

> [ข้อควรระวัง] หาก Build บนชิป Apple Silicon แล้ว Push ขึ้น Cloud ตรงๆ Server อาจจะรันไม่ขึ้นและฟ้อง Error: **`exec /bin/sh: exec format error`**

**ทางแก้:** ใช้ **Docker Buildx** ร่วมกับ QEMU เพื่อ Build ให้รองรับทั้งสองสถาปัตยกรรมพร้อมกัน:
```yaml
- name: Set up QEMU
  uses: docker/setup-qemu-action@v3

- name: Set up Docker Buildx
  uses: docker/setup-buildx-action@v3

- name: Build and Push Multi-arch Image
  uses: docker/build-push-action@v5
  with:
    platforms: linux/amd64,linux/arm64
    push: true
    tags: ghcr.io/${{ github.repository }}:latest
```

---

## 5. ตัวอย่าง Workflow การ Build & Push ขึ้น GHCR

```yaml
name: Build and Push to GHCR

on:
  push:
    branches: [ "main" ]
    tags: [ 'v*.*.*' ]

# กำหนดสิทธิ์ให้ GITHUB_TOKEN สามารถเขียน Packages ได้
permissions:
  contents: read
  packages: write

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4

      - name: 2. Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: 3. Log in to GitHub Container Registry (GHCR)
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: 4. Extract Metadata & Generate Tags
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}
          tags: |
            type=sha,format=short,prefix=sha-
            type=ref,event=branch
            type=semver,pattern={{version}}

      - name: 5. Build and Push Container Image
        uses: docker/build-push-action@v5
        with:
          context: ./sample-app
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดการใช้ `secrets.GITHUB_TOKEN` ในการ Login เข้า GHCR จึงปลอดภัยกว่าการสร้าง Personal Access Token (PAT) มาใส่เป็น Secret ด้วยตนเอง?
2. หากคุณต้องการให้ทีม Operations สามารถ Rollback ระบบกลับไปยังเวอร์ชันก่อนหน้าได้ทันทีเมื่อเกิดเหตุฉุกเฉิน คุณควรเลือกใช้ Image Tag รูปแบบใด?
3. Docker Build Cache ชนิด `type=gha` (GitHub Actions Cache) ช่วยแก้ปัญหาความเร็วในการรัน `docker build` บน Cloud Runner ได้อย่างไร?


---

# Week 08: Serverless Containers on Google Cloud Run

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจแนวคิด Serverless Containers:** เปรียบเทียบข้อดี-ข้อจำกัดระหว่าง Virtual Machines (Compute Engine), Kubernetes (GKE) และ Serverless (Cloud Run)
2. **เข้าใจสถาปัตยกรรมภายในของ Google Cloud Run:** Revisions, Traffic Splitting, Auto-scaling (Scale to Zero) และ Concurrency
3. **เข้าใจ Container Runtime Contract:** ข้อกำหนดของ Cloud Run (การรับฟัง `$PORT`, ความเป็น Stateless, และการจัดการ Graceful Shutdown ด้วย SIGTERM)
4. **จัดการปัญหา Cold Start:** การตั้งค่า Minimum Instances (`--min-instances`) และ CPU Allocation
5. **จัดการ Secret และความปลอดภัยอย่างเป็นระบบ:** การเชื่อมต่อ Secret Manager และการกำหนดสิทธิ์ผ่าน Cloud IAM

---

## 2. Serverless Containers Paradigm (ทำไมต้อง Cloud Run?)

ในการรัน Container บน Public Cloud (GCP) เรามี 3 ตัวเลือกหลัก:

```text
  [ Compute Engine (IaaS) ] ──> ต้องดูแล OS เอง, Patch เอง, สเกลช้า (นาที), จ่ายเงิน 24/7
            ⬇
  [ Google Kubernetes Engine ] ──> ยืดหยุ่นสูงสุด, ควบคุมได้ทุกอย่าง, แต่ต้องบริหาร Cluster ซับซ้อน
            ⬇
  [ Google Cloud Run (Serverless) ]  จุดสมดุลของ DevOps ยุคใหม่!
     • ดูแลแค่ Container Image อย่างเดียว (No Infrastructure to manage)
     • สเกลอัตโนมัติจาก 0 ไปถึง 1,000 instances ได้ในเสี้ยววินาที
     • คิดเงินเป็นมิลลิวินาทีตามการใช้งานจริง (ถ้าไม่มีคนเข้าเว็บ = ค่าบริการเป็น 0 บาท)
     • มี HTTPS URL และ SSL Certificate ฟรีให้ทันที
```

---

## 3. Container Runtime Contract (ข้อกำหนดของ Cloud Run)

เพื่อให้ Container ของเราสามารถรันบน Cloud Run ได้อย่างราบรื่น แอปพลิเคชันต้องปฏิบัติตามข้อตกลงพื้นฐานดังนี้:

```text
  1. ฟังที่ Port จาก Environment Variable $PORT (โดยปกติ Cloud Run จะส่ง PORT=8080 มาให้):
     CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]

  2. Stateless (ไม่เก็บข้อมูลถาวรไว้ในเครื่อง):
     • ไฟล์ใน Container เป็น In-memory filesystem
     • หากต้องการเก็บไฟล์ ให้บันทึกไปที่ Google Cloud Storage (GCS) หรือ Cloud SQL

  3. Graceful Termination (การรองรับ SIGTERM):
     • เมื่อระบบจะปิด Container (เช่น ลดสเกล) Cloud Run จะส่งสัญญาณ SIGTERM ล่วงหน้า 10 วินาที
     • แอปพลิเคชันต้องดักรับสัญญาณ เพื่อปิด Connection Database หรือเคลียร์งานที่ค้างให้เรียบร้อย
```

---

## 4. Revisions & Traffic Splitting (พลังของการทดสอบบน Cloud)

ทุกครั้งที่เรา Deploy Container ใหม่ Cloud Run จะสร้าง **Revision** ตัวใหม่ให้อัตโนมัติ โดยไม่ทำลาย Revision เก่า:

```text
                         [ Incoming HTTPS Traffic ]
                                     │
                                     ▼
                        +──────────────────────────+
                        |  Cloud Run Load Balancer |
                        +──────────────────────────+
                               /            \
                       90%    /              \   10% (Canary Testing)
                             ▼                ▼
                 [ Revision: v1 (เก่า) ]   [ Revision: v2 (ใหม่) ]
                 • โค้ดเดิมที่นิ่งแล้ว       • โค้ดใหม่ที่กำลังลองปล่อย
```

* **Zero-Downtime Deployment:** ระบบจะไม่สลับทราฟฟิกไปหา Revision ใหม่ จนกว่า Container ใหม่จะผ่าน Healthcheck สตาร์ตเสร็จสมบูรณ์
* **Instant Rollback:** หาก Revision ใหม่พัง สามารถคลิกสลับทราฟฟิก 100% กลับมาที่ Revision เก่าได้ใน 1 วินาที โดยไม่ต้อง Deploy ใหม่

---

## 5. คำสั่งการ Deploy ด้วย `gcloud` CLI

```bash
# 1. ยืนยันตัวตนและตั้งค่าโปรเจกต์
gcloud auth login
gcloud config set project <PROJECT_ID>

# 2. สั่ง Deploy จาก Source Code โดยตรง (Cloud Build จะ Build เป็น Image ให้อัตโนมัติ)
gcloud run deploy devops-sample-api \
  --source=./sample-app \
  --region=asia-southeast1 \
  --allow-unauthenticated \
  --port=8080 \
  --memory=512Mi \
  --cpu=1 \
  --min-instances=0 \
  --max-instances=5 \
  --set-env-vars="ENVIRONMENT=production"
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. Concurrency ใน Cloud Run (เช่น default คือ 80 requests ต่อ instance) แตกต่างจากการทำงานของ AWS Lambda ที่มี Concurrency เป็น 1 อย่างไร?
2. อาการ "Cold Start" บน Cloud Run คืออะไร มีสาเหตุมาจากอะไร และเราสามารถตั้งค่าเพื่อบรรเทาปัญหานี้ได้อย่างไร?
3. ทำไมเราจึงไม่ควรเขียนไฟล์ที่ผู้ใช้อัปโหลด (เช่น ไฟล์รูปภาพโปรไฟล์) ลงในโฟลเดอร์ของ Container บน Cloud Run โดยตรง?


---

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

## 2. Continuous Delivery vs Continuous Deployment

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

## 3. ความปลอดภัยในการเชื่อมต่อ: ทำไมต้องเลิกใช้ Service Account Key?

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

## 4. ตัวอย่างไฟล์ Full-Pipeline: CI/CD สู่ Google Cloud Run

```yaml
name: Deploy to Google Cloud Run

on:
  push:
    branches: [ "main" ]

env:
  PROJECT_ID: ${{ secrets.GCP_PROJECT_ID }}
  REGION: asia-southeast1
  SERVICE_NAME: devops-sample-api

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
    needs: test  #  ต้องผ่าน Test ก่อนเท่านั้นจึงจะเริ่ม Deploy!
    runs-on: ubuntu-latest
    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4

      - name: 2. Authenticate to Google Cloud
        uses: google-github-actions/auth@v2
        with:
          credentials_json: ${{ secrets.GCP_SA_KEY }} # หรือใช้ Workload Identity Provider

      - name: 3. Set up Cloud SDK
        uses: google-github-actions/setup-gcloud@v2

      - name: 4. Deploy to Cloud Run
        id: deploy
        uses: google-github-actions/deploy-cloudrun@v2
        with:
          service: ${{ env.SERVICE_NAME }}
          region: ${{ env.REGION }}
          source: ./sample-app
          flags: '--allow-unauthenticated --port=8080'

      - name: 5. Post-Deployment Smoke Test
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

## 5. Deployment Strategies (กลยุทธ์การปล่อยซอฟต์แวร์)

```text
1. Blue-Green Deployment:
   • มี 2 Environment พร้อมกัน: Blue (เก่า รันอยู่) และ Green (ใหม่ รอสลับ)
   • สลับ Load Balancer ให้ทราฟฟิก 100% วิ่งไป Green ทันทีเมื่อเทสเสร็จ
   • ข้อดี: สลับได้ทันที, ย้อนกลับได้ทันที (Zero-downtime)

2. Canary Releases:
   • ทยอยปล่อยให้ผู้ใช้กลุ่มเล็กๆ (เช่น 5% หรือ 10%) ก่อน เพื่อดู Error Rate บน Production
   • ถ้าไม่มีปัญหา จึงค่อยเพิ่มเป็น 25% -> 50% -> 100%

3. Rolling Updates:
   • ทยอยแทนที่ Container ทีละตัว (1 ใน 4 -> 2 ใน 4 -> ครบ 100%)
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดขั้นตอน Smoke Test หลังการ Deploy จึงจำเป็น แม้ว่าโค้ดจะผ่าน Unit Test ในช่วง CI มาอย่างสมบูรณ์แล้วก็ตาม?
2. อธิบายหลักการทำงานของ Canary Release และยกตัวอย่างสถานการณ์ที่กลยุทธ์นี้ช่วยป้องกันหายนะของระบบได้อย่างชัดเจน
3. หากขั้นตอน Post-deployment Smoke Test พบข้อผิดพลาด ระบบ CI/CD ที่ดีควรมีกลไกตอบสนองอย่างไรโดยอัตโนมัติ?


---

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

## 2. ทำไมต้องใช้ Infrastructure as Code (IaC)?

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

## 3. Declarative vs Imperative Approach

```text
1. Imperative (สไตล์ Shell Script / gcloud CLI): "บอกวิธีทำทีละสเต็ป"
   • "สร้าง VM ขึ้นมา 1 ตัว -> ตรวจสอบว่าเสร็จไหม -> เปิด Port 80 -> ถ้ามีอยู่แล้วให้ข้าม"
   • ปัญหา: เขียนยาก ต้องดักเงื่อนไข if-else มากมายเพื่อไม่ให้สร้างซ้ำ

2. Declarative (สไตล์ Terraform / HCL): "บอกผลลัพธ์สุดท้ายที่ต้องการ (Desired State)"
   • "ฉันต้องการให้มี Cloud Run ชื่อ api ขนาด RAM 512MB จำนวน 1 ตัว"
   • Terraform จะไปเช็ก Cloud เองว่าตอนนี้มีอะไรอยู่ และจะคำนวณส่วนต่าง (Diff) เพื่อไปทำให้ถึงจุดนั้นอัตโนมัติ
```

---

## 4. หัวใจสำคัญ: The Terraform State File (`terraform.tfstate`)

Terraform รู้ได้อย่างไรว่าอะไรถูกสร้างไปแล้ว? คำตอบคือ **State File**:

```text
  [ Code (.tf files) ]        [ State File (terraform.tfstate) ]        [ Actual Cloud Resources ]
   "ฉันต้องการ Bucket A"  <═════>   "จำไว้ว่า Bucket A ถูกสร้างแล้ว"  <═════>   GCS: gs://my-bucket-a
```

> [ข้อควรระวัง] **กฎเหล็กของ Terraform State:**
> 1. **ห้าม Commit `terraform.tfstate` เข้า Git เด็ดขาด!** เพราะใน State อาจมี Sensitive Data หรือ Password ที่สร้างขึ้นมา
> 2. **ต้องเก็บไว้บน Remote Backend (เช่น GCS Bucket หรือ Terraform Cloud)** เพื่อให้ทีมทำงานร่วมกันได้ และมีระบบ **State Locking** ป้องกันไม่ให้คนสองคนสั่ง Apply พร้อมกันจน State พัง

---

## 5. ตัวอย่างโค้ด Terraform สำหรับสร้าง Google Cloud Run (`main.tf`)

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

## 6. วงจรคำสั่ง Terraform Workflow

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

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. คำสั่ง `terraform plan` กับ `terraform apply` แตกต่างกันอย่างไร และทำไมในระดับองค์กรจึงต้องสั่ง `plan` ให้ทีม Review ก่อนสั่ง `apply` เสมอ?
2. อาการ "Configuration Drift" คืออะไร และ Terraform สามารถตรวจจับปัญหานี้ได้อย่างไร?
3. เพราะเหตุใดเราจึงต้องจัดเก็บ `terraform.tfstate` ไว้บน Remote Backend (เช่น GCS) พร้อมเปิดระบบ State Locking แทนที่จะเก็บไว้ในเครื่องของตนเอง?


---

# Week 11: Container Orchestration with Kubernetes (K8s Foundations)

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจความจำเป็นของ Container Orchestration:** ทำไม Docker Standalone / Compose ถึงไม่เพียงพอสำหรับระบบขนาดใหญ่
2. **เข้าใจสถาปัตยกรรมของ Kubernetes:** แยกแยะหน้าที่ระหว่าง Control Plane (API Server, etcd, Scheduler, Controller Manager) และ Worker Nodes (kubelet, kube-proxy, containerd)
3. **เข้าใจ Object สำคัญของ Kubernetes:** Pods, ReplicaSets, Deployments, Services (ClusterIP, NodePort, LoadBalancer), ConfigMaps และ Secrets
4. **เขียน Kubernetes Manifests (YAML)** เพื่อสั่งรันแอปพลิเคชันแบบ High Availability (HA) พร้อมคุณสมบัติ Self-Healing
5. **ใช้คำสั่ง `kubectl` พื้นฐาน** ในการตรวจสอบสถานะ, สตรีม Log, และควบคุมการ Rollout / Rollback

---

## 2. ทำไมต้องใช้ Kubernetes (K8s)?

เมื่อระบบเติบโตจาก 1-2 Containers กลายเป็นหลายร้อย Containers บนเซิร์ฟเวอร์หลายสิบเครื่อง มนุษย์ไม่สามารถเข้าไปเฝ้าได้ตลอด 24 ชั่วโมง:

```text
  สิ่งที่ Kubernetes จัดการให้อัตโนมัติ:
  • Service Discovery & Load Balancing: จัดสรรทราฟฟิกไปยัง Pods ที่พร้อมใช้งาน
  • Self-Healing: ถ้า Container หรือ Node ดับ K8s จะสร้างตัวใหม่ทดแทนทันที
  • Automated Rollouts & Rollbacks: ทยอยอัปเดตเวอร์ชันใหม่โดยระบบไม่ดับ
  • Horizontal Pod Autoscaler (HPA): เพิ่มจำนวน Pod เมื่อ CPU/RAM พุ่งสูง
```

---

## 3. สถาปัตยกรรมของ Kubernetes (K8s Architecture)

```text
  +─────────────────────────────────────────────────────────────────────────────+
  |                        CONTROL PLANE (สมองของคลัสเตอร์)                       |
  |                                                                             |
  |  • kube-apiserver: ประตูหน้าด่านรับคำสั่งจาก kubectl                         |
  |  • etcd: ฐานข้อมูล Key-Value เก็บสถานะทั้งหมดของคลัสเตอร์                     |
  |  • kube-scheduler: คัดเลือก Node ที่เหมาะสมในการวาง Pod ใหม่                  |
  |  • kube-controller-manager: คอยตรวจสถานะจริงเทียบกับ Desired State (Self-heal)|
  +─────────────────────────────────────────────────────────────────────────────+
                                         │
                         คำสั่งสื่อสารผ่าน Network ปลอดภัย
                                         │
        ┌────────────────────────────────┴────────────────────────────────┐
        ▼                                                                 ▼
  +───────────────────────────────+               +───────────────────────────────+
  |    WORKER NODE 1 (เครื่องรัน)   |               |    WORKER NODE 2 (เครื่องรัน)   |
  |                               |               |                               |
  |  • kubelet: สายสืบรับคำสั่ง     |               |  • kubelet                    |
  |  • kube-proxy: คุม Route/IP   |               |  • kube-proxy                 |
  |  • containerd: รัน Container  |               |  • containerd                 |
  |                               |               |                               |
  |   [ Pod 1 ]      [ Pod 2 ]    |               |   [ Pod 3 ]      [ Pod 4 ]    |
  +───────────────────────────────+               +───────────────────────────────+
```

---

## 4. ลำดับชั้นของ Kubernetes Objects

```text
   Deployment (ดูแลการ Rollout, Rollback และกำหนดจำนวน Replicas: 3)
        │
        ▼
   ReplicaSet (รับประกันว่าต้องมี Pod วิ่งอยู่ตามจำนวนเป๊ะๆ เสมอ)
        │
        ├── Pod 1 (มี IP ของตัวเอง, ข้างในมี Container รันอยู่)
        ├── Pod 2
        └── Pod 3
        ▲
        │ เชื่อมโยงด้วย Label Selector (app: fastapi-api)
   Service (ClusterIP/LoadBalancer: ทำหน้าที่แจก IP กลางและทำ Load Balance ให้ Pods)
```

| Kubernetes Object | หน้าที่ |
| :--- | :--- |
| **Pod** | หน่วยย่อยที่สุดที่ K8s บริหารจัดการ (1 Pod บรรจุ 1 หรือหลาย Containers ที่แชร์ Network ร่วมกัน) |
| **Deployment** | กำหนดสเปกต์ของ Pod และ Desired Replicas พร้อมดูแลการอัปเดตแบบ Rolling Update |
| **Service (ClusterIP)** | กำหนด Virtual IP ภายใน เพื่อให้ Pod อื่นเรียกหาได้เสถียร (แม้ Pod จะเกิด/ดับตลอดเวลา) |
| **Service (LoadBalancer)** | ขอ Public IP จาก Cloud Provider เพื่อเปิดรับทราฟฟิกจากผู้ใช้ภายนอก |
| **ConfigMap / Secret** | แยก Environment Variables และ Password ออกจาก Image เพื่อความยืดหยุ่น |

---

## 5. ตัวอย่าง Kubernetes Manifests (`deployment-and-service.yaml`)

```yaml
# 1. นิยาม Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fastapi-deployment
  labels:
    app: fastapi-app
spec:
  replicas: 3 # รันสำรอง 3 Pods พร้อมกัน
  selector:
    matchLabels:
      app: fastapi-app
  template:
    metadata:
      labels:
        app: fastapi-app
    spec:
      containers:
        - name: api-container
          image: ghcr.io/my-org/sample-app:v1.0.0
          ports:
            - containerPort: 8080
          resources:
            requests:
              cpu: "100m"
              memory: "128Mi"
            limits:
              cpu: "500m"
              memory: "512Mi"
          livenessProbe:
            httpGet:
              path: /health
              port: 8080
            initialDelaySeconds: 5
            periodSeconds: 10
---
# 2. นิยาม Service
apiVersion: v1
kind: Service
metadata:
  name: fastapi-service
spec:
  type: LoadBalancer # ขอ Public IP
  selector:
    app: fastapi-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
```

---

## 6. คำสั่ง `kubectl` ที่จำเป็นในชีวิตจริง

```bash
# ดูรายการ Pods และสถานะ
kubectl get pods -o wide

# สั่งเพิ่ม/ลดจำนวน Replicas แบบเร่งด่วน
kubectl scale deployment fastapi-deployment --replicas=5

# ดูประวัติการ Rollout และสั่งย้อนกลับ
kubectl rollout history deployment/fastapi-deployment
kubectl rollout undo deployment/fastapi-deployment

# สตรีมดู Log จาก Pod
kubectl logs -f -l app=fastapi-app --tail=50
```

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดเราจึงไม่ควรสร้าง `Pod` ตรงๆ แต่ควรสร้างผ่าน `Deployment` เสมอในระบบ Production?
2. หากเราสั่ง `kubectl delete pod <pod-name>` ไป 1 ตัว ทำไมไม่กี่วินาทีต่อมาจึงมี Pod ใหม่ถูกสร้างขึ้นมาแทนที่ทันที? (อธิบายผ่านกลไก Desired State)
3. ความแตกต่างระหว่าง `Liveness Probe` และ `Readiness Probe` ใน Kubernetes คืออะไร?


---

# Week 12: Observability: Metrics with Prometheus & Grafana

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **แยกแยะความแตกต่างระหว่าง Monitoring (การเฝ้าระวัง) และ Observability (การสังเกตการณ์ระบบ)** ผ่าน 3 เสาหลัก (Metrics, Logs, Traces)
2. **เข้าใจกลไกการเก็บข้อมูลของ Prometheus (Pull-based Scraper):** การทำงานของ Target Scrape, Time-Series Database (TSDB) และ Exporters
3. **จำแนกประเภทของ Prometheus Metrics:** Counter, Gauge, Histogram, และ Summary
4. **ประยุกต์ใช้ระเบียบวิธีวัดผลระดับโลก:** **USE Method** (สำหรับทรัพยากรฮาร์ดแวร์) และ **RED Method** (สำหรับ Microservices/Web API)
5. **เขียนคำสั่ง PromQL พื้นฐาน** (`rate()`, `sum by()`, `histogram_quantile()`) เพื่อวิเคราะห์ปัญหาและสร้าง Dashboard ใน Grafana

---

## 2. Monitoring vs Observability

```text
  Monitoring (แบบดั้งเดิม - รู้ว่าเกิดอะไรขึ้น):
  • "ระบบกำลังบอกเราว่า: Server CPU พุ่ง 95% หรือ API พัง (HTTP 500)!"
  • เป็นเชิงรับ (Reactive) และตอบคำถามได้เฉพาะสิ่งที่เรารู้อยู่แล้ว (Known-Unknowns)

  Observability (ยุค DevOps - เข้าใจว่าทำไมถึงเกิด):
  • "ทำไมคำสั่งซื้อของผู้ใช้กลุ่ม A ในช่วงเวลานี้ถึงช้าผิดปกติ?"
  • เป็นการอนุมานสถานะภายในของระบบผ่านข้อมูล Output 3 ชนิด (The Three Pillars):
      1. Metrics: ตัวเลขเชิงสถิติตามเวลา (Numeric Time-Series Data)
      2. Logs: บันทึกเหตุการณ์ที่เกิดขึ้นทีละบรรทัด (Event-driven Text)
      3. Traces: การติดตามเส้นทางการวิ่งของ Request ข้าม Microservices
```

---

## 3. สถาปัตยกรรมของ Prometheus & Grafana

Prometheus ใช้โมเดลแบบ **Pull Model (Scraping)** ซึ่งเป็นเอกลักษณ์สำคัญ:

```text
  +─────────────────────────────────────────────────────────────────────────────+
  |                             PROMETHEUS SERVER                               |
  |                                                                             |
  |   Retrieval (Scraper) ──(ดึงข้อมูลทุก 15s)──> [ Target: /metrics endpoint ] |
  |           │                                                                 |
  |           ▼                                                                 |
  |   TSDB (Time-Series Database บน Disk)                                       |
  |           │                                                                 |
  |           ▼                                                                 |
  |      PromQL Engine ──(แจ้งเตือน)──> [ Alertmanager ] ──> Slack / PagerDuty  |
  +─────────────────────────────────────────────────────────────────────────────+
              ▲
              │ PromQL Queries
  +───────────────────────+
  |    GRAFANA DASHBOARD  | (หน้าจอแสดงผลกราฟสวยงาม, กรองตามเวลา)
  +───────────────────────+
```

---

## 4. ชนิดของ Metrics ใน Prometheus

```text
1. Counter (ตัวนับที่เพิ่มขึ้นเรื่อยๆ ห้ามลดลง เว้นแต่ระบบรีสตาร์ต):
   • เช่น: http_requests_total (นับจำนวนคำขอที่เข้ามา)
   • ต้องใช้ร่วมกับ rate() หรือ irate() เพื่อหาความเร็วต่อวินาทีเสมอ!

2. Gauge (ค่าที่ขึ้นๆ ลงๆ ได้ตลอดเวลา):
   • เช่น: node_memory_usage_bytes, active_db_connections

3. Histogram (การแจกแจงความถี่เป็นช่องๆ หรือ Buckets):
   • เช่น: http_request_duration_seconds_bucket (เวลาที่ใช้ตอบสนอง)
   • ใช้คำนวณ Percentile เช่น p95, p99 ได้อย่างแม่นยำ

4. Summary (คล้าย Histogram แต่คำนวณ Quantiles ฝั่ง Client)
```

---

## 5. ระเบียบวิธีวัดผล: USE Method vs RED Method

### 5.1 RED Method (สำหรับ Web APIs / Microservices)
คิดค้นโดย Tom Wilkie เพื่อติดตามประสบการณ์ของผู้ใช้งานโดยตรง:
* **R - Rate:** อัตราทราฟฟิกคำขอต่อวินาที (Requests per Second - RPS)
  ```promql
  sum(rate(http_requests_total[5m]))
  ```
* **E - Errors:** จำนวนคำขอที่เกิดข้อผิดพลาด (Failed Requests: HTTP 5xx)
  ```promql
  sum(rate(http_requests_total{status=~"5.."}[5m]))
  ```
* **D - Duration:** เวลาที่ใช้ในการประมวลผลคำขอ (Latency / Response Time)
  ```promql
  histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))
  ```

### 5.2 USE Method (สำหรับ Infrastructure / Hardware)
คิดค้นโดย Brendan Gregg เพื่อวิเคราะห์ปัญหาระบบคอขวด:
* **U - Utilization:** ทรัพยากรถูกใช้งานไปกี่เปอร์เซ็นต์ (เช่น CPU 80%)
* **S - Saturation:** มีงานรอคิวล้นหรือไม่ (Queue Length / Load Average)
* **E - Errors:** มีฮาร์ดแวร์หรือแพ็กเก็ต Network ตกหล่นหรือไม่ (Device Errors)

---

## 6. การสร้าง Expose Endpoint ใน FastAPI (`/metrics`)

```python
from fastapi import FastAPI
from prometheus_client import Counter, Histogram, make_asgi_app

app = FastAPI()

# 1. นิยาม Metric
REQUEST_COUNT = Counter("api_requests_total", "Total request count", ["method", "endpoint", "status"])
REQUEST_LATENCY = Histogram("api_request_duration_seconds", "Request latency")

# 2. ผูก Prometheus metrics route
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)
```

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมเราจึงไม่ควรนำค่า Counter (เช่น `http_requests_total`) มาพลอตกราฟตรงๆ แต่ต้องครอบด้วยฟังก์ชัน `rate()` เสมอ?
2. ในการวิเคราะห์ Latency ของระบบ ทำไมการดูค่า **Percentile 95 (p95) หรือ Percentile 99 (p99)** ถึงสะท้อนปัญหาจริงของผู้ใช้ได้ดีกว่าค่าเฉลี่ย (Average)?
3. อธิบายข้อดีของโมเดล Pull (ที่ Prometheus เดินไปดึงข้อมูลเอง) เทียบกับโมเดล Push (ที่แอปยิงข้อมูลไปหาเซิร์ฟเวอร์)


---

# Week 13: Centralized Logging & Distributed Tracing (Observability Deep-Dive)

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **วิเคราะห์ข้อจำกัดของ Unstructured Text Logs** และเปลี่ยนผ่านสู่มาตรฐาน **Structured JSON Logging**
2. **เข้าใจสถาปัตยกรรมของ Centralized Logging Pipeline:** Log Generator -> Log Shipper/Agent -> Central Storage (Google Cloud Logging / Grafana Loki) -> Visualization
3. **เข้าใจหลักการของ Distributed Tracing:** Spans, Root Span, Trace Context Propagation (W3C `traceparent`) ข้ามขอบเขตของ Microservices
4. **นำมาตรฐาน OpenTelemetry (OTel)** มาใช้ในการ Instrument โค้ดเพื่อเก็บข้อมูล Telemetry
5. **สร้างระบบ Correlation ระหว่าง Logs และ Traces:** การแนบ `trace_id` ลงใน Log ทุกบรรทัดเพื่อคลิกข้ามไปดูจังหวะที่ระบบช้าได้ทันที

---

## 2. Unstructured vs Structured Logging

ในระบบดั้งเดิม นักพัฒนามักใช้คำสั่ง `print()` แบบข้อความธรรมดา:

```text
[ไม่ผ่าน] Unstructured Log (ยากต่อการค้นหาและวิเคราะห์):
2026-11-27 10:15:20 ERROR User 104 failed to checkout with payment gateway timeout

• ปัญหา: คอมพิวเตอร์ไม่เข้าใจความหมาย ถ้าจะกรองต้องเขียน Regex ซับซ้อนและกิน CPU สูง
-------------------------------------------------------------------------------------
[ผ่าน] Structured JSON Log (มาตรฐานสากลระดับ Production):
{
  "timestamp": "2026-11-27T10:15:20.123Z",
  "level": "ERROR",
  "service": "order-service",
  "environment": "production",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "user_id": 104,
  "action": "checkout",
  "error": "PaymentGatewayTimeout",
  "message": "Payment processing timed out after 5000ms"
}

• ข้อดี: ระบบค้นหา (Cloud Logging/Loki) สามารถ Index คีย์ `user_id` หรือ `trace_id` ได้ทันที
```

---

## 3. ทำไมต้องมี Distributed Tracing?

ในยุคของ Microservices คำขอ 1 ครั้งจากผู้ใช้อาจวิ่งผ่านบริการย่อยนับสิบตัว:

```text
  [ Client ] ──(1)──> [ API Gateway ] ──(2)──> [ Order Service ] ──(3)──> [ Payment Service ]
                                                      │                               │
                                                     (4)                             (5)
                                                      ▼                               ▼
                                               [ PostgreSQL ]                 [ 3rd Party Bank ]
```

* หากระบบตอบสนองช้าไป 8 วินาที: **บริการไหนเป็นตัวการ?**
* **Distributed Tracing** จะสร้าง **Trace ID** ตัวเดียวที่ส่งต่อข้ามทุก Services ผ่าน HTTP Header (`traceparent`) และบันทึกเวลาที่ใช้ในแต่ละช่วง (Span) ในรูปแบบ Waterfall Chart ทำให้เห็นคอขวดได้ในพริบตา!

---

## 4. ตัวอย่างการเขียน Structured Logger ใน Python (FastAPI)

```python
import logging
import json
import uuid
from fastapi import FastAPI, Request

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "request_id": getattr(record, "request_id", None)
        }
        return json.dumps(log_record)

# ติดตั้ง Custom Formatter
logger = logging.getLogger("api_logger")
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)
logger.setLevel(logging.INFO)

app = FastAPI()

@app.middleware("http")
async def add_correlation_id(request: Request, call_next):
    # ดึง Request ID จาก Header หรือสร้างใหม่
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    request.state.request_id = request_id
    
    logger.info("Incoming request", extra={"request_id": request_id})
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response
```

---

## 5. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เมื่อเกิดข้อผิดพลาดระดับ Production ทำไมการมี `trace_id` กำกับอยู่ในไฟล์ Log จึงช่วยลดเวลา MTTR (Mean Time to Restore) ของวิศวกรได้อย่างมหาศาล?
2. กฎบัตร W3C Trace Context มีความสำคัญอย่างไรในการส่งข้อมูลข้าม Microservices ที่พัฒนาด้วยภาษาโปรแกรมต่างกัน (เช่น Go คุยกับ Python)?
3. การตั้ง Log Level เช่น `DEBUG` ในสภาพแวดล้อม Production ก่อให้เกิดผลกระทบเชิงลบด้านใดบ้างต่อระบบและค่าใช้จ่ายคลาวด์?


---

# Week 14: DevSecOps: Shift-Left Security & Automated Scanning

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจปรัชญา Shift-Left Security:** การย้ายการตรวจสอบความปลอดภัยมาไว้ตั้งแต่ช่วงต้นของกระบวนการพัฒนา (Coding & CI)
2. **จำแนกประเภทของการทดสอบความปลอดภัยใน CI/CD Pipeline:** Secret Scanning, SAST, SCA, Container Scanning, และ DAST
3. **เข้าใจเกณฑ์วัดระดับความรุนแรงของช่องโหว่ (CVSS Base Score):** Critical, High, Medium, และ Low
4. **ใช้เครื่องมือสแกนช่องโหว่ระดับสากล:** **Gitleaks** (ตรวจจับ Secrets) และ **Trivy** (ตรวจจับช่องโหว่ใน Container Image และ OS Packages)
5. **สร้าง Security Gate บน GitHub Actions:** การสั่งให้ Pipeline Fail อัตโนมัติเมื่อตรวจพบช่องโหว่ระดับ Critical/High

---

## 2. The Shift-Left Security Philosophy

ในอดีต ความปลอดภัย (Security) มักเป็นขั้นตอนสุดท้ายก่อนปล่อยระบบ ซึ่งทำให้ค่าใช้จ่ายในการแก้ไขสูงมาก:

```text
  Traditional Security:
  [ Plan -> Code -> Build -> Test -> Deploy ] ──>  [ Security Audit (สัปดาห์สุดท้าย!) ]
  • ปัญหา: พบช่องโหว่ใหญ่ตอนใกล้เปิดตัว ต้องรื้อแก้โค้ดใหม่ทั้งหมด หรือปล่อยระบบทั้งที่มีช่องโหว่

  DevSecOps (Shift-Left):
  [ Plan ->  Code ->  Build ->  Test ->  Deploy ->  Monitor ]
             │           │           │
       Secret Scan    SAST/SCA    Container Scan (Trivy)
  • ตรวจสอบความปลอดภัยตั้งแต่ก้าวแรก พบเร็ว แก้ง่าย ปลอดภัยตลอดวงจรชีวิต
```

---

## 3. The 4 Pillars of Automated Security Testing

```text
  1. Secret Scanning (Gitleaks, Trufflehog):
     • ค้นหา API Keys, รหัสผ่าน, Private Keys ที่อาจเผลอ Commit เข้า Git

  2. Static Application Security Testing (SAST - Bandit, Semgrep):
     • สแกนหาช่องโหว่ใน Source Code (เช่น SQL Injection, Hardcoded Passwords, Insecure Eval)

  3. Software Composition Analysis (SCA - Dependabot, pip-audit):
     • สแกน Open-source Dependencies และ Libraries ใน requirements.txt เทียบกับฐานข้อมูล CVE

  4. Container Image Scanning (Aqua Trivy, Grype):
     • สแกน Base Image และ OS Packages (Debian/Alpine) ใน Container ว่ามีช่องโหว่หรือไม่
```

---

## 4. ตัวอย่างการเพิ่ม Security Gate ใน GitHub Actions (`security.yml`)

```yaml
name: DevSecOps Automated Scanning

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  security-audit:
    name: Security Auditing
    runs-on: ubuntu-latest
    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0 # ดึง History ทั้งหมดเพื่อตรวจย้อนหลัง

      # ---------------------------------------------------------
      # ด่านที่ 1: ตรวจจับ Secrets ตกค้างด้วย Gitleaks
      # ---------------------------------------------------------
      - name: 2. Run Gitleaks (Secret Detection)
        uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

      # ---------------------------------------------------------
      # ด่านที่ 2: ตรวจสอบ Dependencies ด้วย pip-audit
      # ---------------------------------------------------------
      - name: 3. Audit Python Dependencies (SCA)
        run: |
          pip install pip-audit
          pip-audit -r sample-app/requirements.txt

      # ---------------------------------------------------------
      # ด่านที่ 3: Build & สแกน Container Image ด้วย Trivy
      # ---------------------------------------------------------
      - name: 4. Build Local Image
        run: docker build -t local/sample-app:scan sample-app/

      - name: 5. Run Trivy Vulnerability Scanner
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'local/sample-app:scan'
          format: 'table'
          exit-code: '1' #  บังคับ Pipeline ล้มเหลวทันทีถ้าเจอช่องโหว่!
          ignore-unfixed: true
          severity: 'CRITICAL,HIGH'
```

---

## 5. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมการใช้ Base Image ชนิด `python:3.11-alpine` หรือ `python:3.11-slim` จึงมีจำนวนช่องโหว่ความปลอดภัยน้อยกว่า `python:3.11` (Full Image)?
2. หาก Gitleaks ตรวจพบรหัสผ่านใน Git History ย้อนหลังเมื่อ 3 วันที่แล้ว แม้ว่าในโค้ดปัจจุบันจะลบออกไปแล้ว ทำไมเราจึงต้องทำการ Revoke/Rotate รหัสผ่านนั้นใหม่ทันที?
3. อธิบายความแตกต่างระหว่าง CVE (Common Vulnerabilities and Exposures) และ CVSS (Common Vulnerability Scoring System)


---

# Week 15: DevOps Capstone Project Showcase & Professional Portfolio

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **สังเคราะห์องค์ความรู้ทั้งหมดตลอด 15 สัปดาห์:** นำเสนอระบบซอฟต์แวร์ที่มีวงจรส่งมอบแบบ DevOps เต็มรูปแบบ
2. **ปฏิบัติตามเกณฑ์ Live Demonstration Protocol:** สาธิตการแก้ไขโค้ดสดๆ -> การรัน CI อัตโนมัติ -> การ Deploy ขึ้น Google Cloud Run แบบ Zero-Downtime
3. **สื่อสารสถาปัตยกรรมระดับวิศวกร (Architecture Walkthrough):** อธิบายผังระบบ, CI/CD Pipeline, Security Gates, และ Observability Dashboards
4. **จัดทำ Repository Portfolio ระดับมาตรฐานวิชาชีพ:** ปรับปรุง README, สถาปัตยกรรม และ Badges เพื่อใช้แนบในการสมัครงานตำแหน่ง Software Engineer / DevOps Engineer

---

## 2. กติกาและเกณฑ์การนำเสนอโครงงานกลุ่ม (Capstone Presentation)

แต่ละกลุ่มจะมีเวลาในการนำเสนอรวมทั้งสิ้น **15 นาที** (แบ่งเป็น นำเสนอ 10 นาที + ถามตอบโดยอาจารย์และเพื่อนร่วมชั้น 5 นาที):

```text
  [ 0 - 3 นาที ] ──> สรุปแนวคิดของระบบ (System Overview) และผัง Architecture Diagram
  [ 3 - 8 นาที ] ──>  Live Demonstration (สาธิตระบบสดตามขั้นตอนในหัวข้อที่ 3)
  [ 8 - 10 นาที] ──> แสดง Observability Dashboard, Security Scan Report และปัญหาที่พบ
  [ 10 - 15 นาที]──> ถามตอบเชิงลึก (Q&A and Code Review)
```

---

## 3. ขั้นตอนการสาธิตระบบสด (Live Demonstration Protocol)

การสาธิตสดต้องครอบคลุม 4 สเต็ปสำคัญดังนี้:

```text
Step 1: Code Change & Pull Request
  • สมาชิกในกลุ่มเปิด Branch ใหม่ แก้ไขโค้ด (เช่น เพิ่มฟีเจอร์หรือข้อความในหน้าเว็บ)
  • ทำการ Commit และเปิด Pull Request เข้าสู่กิ่ง main
  • แสดงหน้าจอ GitHub Actions CI ที่กำลังรัน Unit Tests และ Security Scan ให้ดูแบบ Real-time

Step 2: Automated Merge & Continuous Deployment
  • เมื่อ CI ผ่านไฟเขียวทั้งหมด ทำการ Merge PR เข้าสู่ main
  • แสดงหน้าจอ CD Pipeline ที่ทำการ Build Container Image ส่งขึ้น Registry
  • อัปเดต Revision ใหม่ขึ้นบน Google Cloud Run

Step 3: Zero-Downtime & Live Verification
  • เปิด URL ของ Production บน Cloud Run ให้ทุกคนเห็นว่าฟีเจอร์ใหม่ปรากฏขึ้นทันที
  • ยืนยันว่าระบบไม่มี Downtime ในระหว่างการอัปเดตเวอร์ชัน

Step 4: Observability in Action
  • ยิงทราฟฟิกเข้าสู่ระบบ แล้วเปิดกราฟ Prometheus / Grafana หรือ Google Cloud Logging
  • แสดงค่า Request Rate (RPS), Latency (p95), และ Log บรรทัดล่าสุดให้เห็น
```

---

## 4. การปรับแต่ง Repository ให้เป็น "Portfolio ระดับเทพ"

หลังจบการนำเสนอ นิสิตทุกคนควรแปลง Repo โครงงานให้กลายเป็นชิ้นงานเด่นบน GitHub โปรไฟล์ของตนเอง:

### Checklist สำหรับ Portfolio ที่บริษัท Tech ต้องการเห็น:
* [ ] **Status Badges ใน README:** ติดตราแสดงผลการรัน CI/CD (เช่น `![CI Status](...)`, `![Code Coverage](...)`)
* [ ] **System Architecture Diagram:** มีแผนภาพแสดงการเชื่อมต่อของบริการต่างๆ (วาดด้วย Mermaid, draw.io หรือ Excalidraw)
* [ ] **Getting Started Guide:** มีคำสั่งบอกวิธีการรัน Local Environment ด้วย `docker compose up` แบบชัดเจน
* [ ] **Clean Commit History:** การเขียน Commit Message ตามมาตรฐาน Conventional Commits แสดงถึงการทำงานแบบมืออาชีพ
* [ ] **Infrastructure as Code:** มีโฟลเดอร์ `terraform/` ที่สามารถ Deploy ระบบซ้ำได้จริง

---

## 5. สรุปภาพรวมองค์ความรู้ตลอดภาคการศึกษา (Course Retrospective)

```text
    "DevOps ไม่ใช่เพียงแค่เครื่องมือ Docker, Kubernetes หรือ GitHub Actions
     แต่คือวัฒนธรรมแห่งการเรียนรู้ ความร่วมมือ และการส่งมอบซอฟต์แวร์ที่มีคุณภาพ
     สู่มือของผู้ใช้งานได้อย่างต่อเนื่อง รวดเร็ว และปลอดภัยสูงสุด"
```

ขอแสดงความยินดีกับนิสิตทุกคนที่ผ่านการลงมือปฏิบัติการจริงตลอด 15 สัปดาห์ และขอให้นำองค์ความรู้นี้ไปต่อยอดในเส้นทางวิศวกรซอฟต์แวร์ต่อไปครับ!


---
