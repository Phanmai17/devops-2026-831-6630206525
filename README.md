# 03659331-66: Software Continuous Development, Integration and Deployment
### การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง
**หลักสูตร วท.บ. วิทยาการและเทคโนโลยีดิจิทัล | ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ | คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

ยินดีต้อนรับสู่วิชา **การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)** ประจำภาคปลาย ปีการศึกษา 2568 รายวิชานี้เน้นการเรียนรู้ผ่านการลงมือปฏิบัติจริง (Hands-on Practice) เพื่อเปลี่ยนนักพัฒนาซอฟต์แวร์ให้เข้าใจวงจรชีวิตการส่งมอบซอฟต์แวร์ยุคใหม่ ตั้งแต่การเขียนโค้ด การทดสอบอัตโนมัติ การสร้าง Container จนถึงการส่งมอบขึ้นระบบ Cloud แบบอัตโนมัติและปลอดภัย

---

## โครงสร้างโฟลเดอร์ในคลังข้อมูลนี้

```text
distech-devops-course/
├── README.md                      # หน้าหลักแนะนำรายวิชาและแนวทางการเรียน
├── syllabus/                      # ประมวลการสอน (Course Syllabus) และเกณฑ์การประเมิน
│   └── course-syllabus.md
├── lectures/                      # สรุปเนื้อหาการบรรยายประจำสัปดาห์ (Week 01 - 15)
│   ├── week-01-intro-devops/
│   ├── week-02-git-basics/
│   └── ...
├── labs/                          # คู่มือปฏิบัติการรายสัปดาห์ (Hands-on Lab Guides)
│   ├── lab-01-environment-setup/
│   ├── lab-02-git-fundamental/
│   └── ...
├── sample-app/                    # เว็บแอปพลิเคชันตัวอย่างสำหรับใช้ทำ Lab และ CI/CD Pipeline
│   ├── src/                       # Source Code (FastAPI REST API)
│   ├── tests/                     # Automated Unit Tests (pytest)
│   ├── Dockerfile                 # Container image specification
│   ├── docker-compose.yml         # Local multi-container setup (App + PostgreSQL)
│   └── .github/workflows/         # ตัวอย่าง GitHub Actions CI/CD Pipeline
└── project/                       # รายละเอียดโครงงานปฏิบัติการกลุ่ม (DevOps Capstone Project)
    ├── project-guidelines.md      # ข้อกำหนดและขอบเขตชิ้นงาน
    └── grading-rubric.md          # เกณฑ์การให้คะแนนและการตรวจงาน
```

---

## การเริ่มต้นใช้งานสำหรับนิสิต (Getting Started for Students)

Repository นี้ถูกจัดทำเป็น **GitHub Template Repository** เพื่อให้นิสิตแต่ละคนนำไปใช้เป็นพื้นที่ส่งงาน ปฏิบัติการ Lab และจัดทำ Portfolio ตลอดทั้งภาคการศึกษา

### 1. การสร้าง Repository ส่วนตัวจาก Template
1. เข้าไปที่หน้า Repository หลักของรายวิชานี้บน GitHub
2. คลิกปุ่มสีเขียว **"Use this template"** -> เลือก **"Create a new repository"**
3. **ตั้งค่า Repository ของตนเอง:**
   * **Repository name:** ตั้งชื่อตามรูปแบบ `devops-2026-<หมู่>-<รหัสนิสิต>` (เช่น `devops-2026-880-66012345`)
   * **Visibility:** เลือกเป็น **`Private`** (เพื่อความปลอดภัยของ Cloud Secrets และป้องกันการคัดลอกโค้ด)
4. **เพิ่มอาจารย์และผู้ช่วยสอน (TA) เป็น Collaborator:**
   * ไปที่แท็บ **Settings** ของ Repo ตนเอง -> เลือกเมนู **Collaborators** (แถบซ้าย)
   * คลิก **Add people** แล้วค้นหา GitHub Username ของอาจารย์ผู้สอน
5. **Clone ลงสู่เครื่องคอมพิวเตอร์ของตนเอง:**
   ```bash
   git clone https://github.com/<your-username>/devops-2026-<student-id>.git
   cd devops-2026-<student-id>
   ```

---

### 2. การดึงเนื้อหาอัปเดตจากอาจารย์ (Syncing with Upstream)

เนื่องจาก Repository ที่สร้างจาก Template จะแยกตัวเป็นอิสระจากคลังข้อมูลหลัก **หากอาจารย์มีการอัปเดตสไลด์ โค้ดตัวอย่าง หรือคู่มือ Lab ใหม่ระหว่างภาคการศึกษา** นิสิตสามารถดึงเนื้อหาใหม่เข้ามาสู่ Repo ของตนเองได้ง่ายๆ ผ่าน Git CLI ดังนี้:

#### สเต็ปที่ 1: ผูก Remote ต้นทาง (ทำครั้งแรกครั้งเดียว)
เปิด Terminal ในโฟลเดอร์โปรเจกต์ของตนเอง แล้วเพิ่ม Remote ชี้ไปยัง Repo หลักของอาจารย์โดยตั้งชื่อว่า `upstream`:
```bash
# ตรวจสอบ remote เดิม (จะมีแค่ origin ของตนเอง)
git remote -v

# เพิ่ม remote ต้นทางของรายวิชา
git remote add upstream https://github.com/Boonchoo-Classroom/distech-devops-course.git

# ตรวจสอบความถูกต้อง (ต้องเห็นทั้ง origin และ upstream)
git remote -v
```

#### สเต็ปที่ 2: ดึงเนื้อหาใหม่เมื่ออาจารย์แจ้งอัปเดต
ทุกครั้งที่อาจารย์ประกาศว่ามีสไลด์ใหม่หรือแก้โจทย์ Lab ให้นิสิตรันชุดคำสั่งนี้:
```bash
# 1. ตรวจสอบว่าโค้ดปัจจุบันในเครื่องตนเอง Commit หรือ Stash เก็บไว้เรียบร้อยแล้ว
git status

# 2. ดึงข้อมูลอัปเดตล่าสุดจากอาจารย์
git fetch upstream

# 3. สลับมาที่กิ่ง main ของตนเอง
git checkout main

# 4. รวมเนื้อหาใหม่จาก upstream เข้ากิ่ง main
git merge upstream/main --allow-unrelated-histories -m "chore: sync course updates from upstream"

# 5. Push การอัปเดตขึ้น GitHub ส่วนตัวของตนเอง
git push origin main
```

> [!TIP]
> **กรณีเกิด Merge Conflict:** หากนิสิตมีการแก้ไขไฟล์ในโฟลเดอร์เดียวกับที่อาจารย์อัปเดต Git จะแจ้งเตือน Conflict ให้นิสิตเปิดไฟล์นั้นใน VS Code แล้วเลือกการเปลี่ยนแปลงที่ต้องการ จากนั้นสั่ง `git add <file>` และ `git commit` เพื่อจบการผสานโค้ดตามปกติ

---

## ตารางการเรียนการสอน (Weekly Roadmap)

| สัปดาห์ | หัวข้อเนื้อหา | สื่อการสอน (Lecture) | คู่มือปฏิบัติการ (Lab) | Stack / Tools |
| :---: | :--- | :---: | :---: | :---: |
| **01** | DevOps Culture & Environment Setup | [Lecture 01](lectures/week-01-intro-devops/) | [Lab 01](labs/lab-01-environment-setup/) | Git, VS Code, Docker Desktop |
| **02** | Git & GitHub Fundamentals | [Lecture 02](lectures/week-02-git-basics/) | [Lab 02](labs/lab-02-git-fundamental/) | Git CLI, GitHub |
| **03** | Git Collaboration & Branching Strategy | [Lecture 03](lectures/week-03-git-flow-collaboration/) | [Lab 03](labs/lab-03-git-flow-collaboration/) | GitHub PR, Code Review |
| **04** | Containerization Basics with Docker | [Lecture 04](lectures/week-04-docker-basics/) | [Lab 04](labs/lab-04-docker-basics/) | Docker, Dockerfile |
| **05** | Multi-Container with Docker Compose | [Lecture 05](lectures/week-05-docker-compose/) | [Lab 05](labs/lab-05-docker-compose/) | Docker Compose, PostgreSQL |
| **06** | Continuous Integration with GitHub Actions | [Lecture 06](lectures/week-06-github-actions-ci/) | [Lab 06](labs/lab-06-github-actions-ci/) | GitHub Actions, Pytest |
| **07** | Automated Container Pipeline & Registry | [Lecture 07](lectures/week-07-ci-docker-registry/) | [Lab 07](labs/lab-07-ci-docker-registry/) | GHCR, Docker Buildx |
| **-** | **สอบกลางภาค (Midterm Practical Lab Exam)** | - | **จับเวลาสอบในห้องปฏิบัติการ** | Git, Docker, CI |
| **08** | Public Cloud & Google Cloud Run | [Lecture 08](lectures/week-08-gcp-cloud-run/) | [Lab 08](labs/lab-08-gcp-cloud-run/) | Google Cloud Platform (GCP) |
| **09** | Continuous Deployment (CD Pipeline) | [Lecture 09](lectures/week-09-cd-pipeline/) | [Lab 09](labs/lab-09-cd-pipeline/) | GitHub Actions + GCP Cloud Run |
| **10** | Infrastructure as Code (IaC) with Terraform | [Lecture 10](lectures/week-10-terraform-iac/) | [Lab 10](labs/lab-10-terraform-iac/) | Terraform, GCP Provider |
| **11** | Container Orchestration with Kubernetes | [Lecture 11](lectures/week-11-kubernetes-intro/) | [Lab 11](labs/lab-11-kubernetes-intro/) | Minikube / K3d, kubectl |
| **12** | Observability: Metrics with Prometheus & Grafana | [Lecture 12](lectures/week-12-monitoring-prometheus-grafana/) | [Lab 12](labs/lab-12-monitoring-prometheus-grafana/) | Prometheus, Grafana |
| **13** | Centralized Logging & Error Tracking | [Lecture 13](lectures/week-13-logging-observability/) | [Lab 13](labs/lab-13-logging-observability/) | Google Cloud Logging / Loki |
| **14** | DevSecOps: Security in CI/CD Pipeline | [Lecture 14](lectures/week-14-devsecops-trivy/) | [Lab 14](labs/lab-14-devsecops-trivy/) | Trivy, Gitleaks, Dependabot |
| **15** | DevOps Capstone Project Presentation | [Lecture 15](lectures/week-15-project-showcase/) | [Showcase](labs/lab-15-project-showcase/) | Live Demonstration |

---

## เครื่องมือที่จำเป็นต้องติดตั้งสำหรับนิสิต (Prerequisites)
1. **Git:** [https://git-scm.com/downloads](https://git-scm.com/downloads)
2. **Visual Studio Code:** [https://code.visualstudio.com/](https://code.visualstudio.com/)
3. **Docker Desktop:** [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/) (หรือ OrbStack สำหรับ macOS)
4. **Google Cloud SDK (`gcloud` CLI):** [https://cloud.google.com/sdk/docs/install](https://cloud.google.com/sdk/docs/install)
5. **Terraform CLI:** [https://developer.hashicorp.com/terraform/install](https://developer.hashicorp.com/terraform/install)
6. **GitHub Account:** สมัครรับสิทธิ์ [GitHub Student Developer Pack](https://education.github.com/pack) ด้วยอีเมลสถาบัน `@ku.th`

---

## ‍ อาจารย์ผู้สอน
* **อ.บุญชู จิตนุพงศ์** (Boonchoo Jitnupong)
* Email: [jitnupong.b@live.ku.th](mailto:jitnupong.b@live.ku.th)
* ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์
