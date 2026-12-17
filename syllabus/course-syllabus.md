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
