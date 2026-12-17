---
marp: true
theme: default
paginate: true
header: "03659331-66: Introduction to Kubernetes"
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
# 03659331-66: Introduction to Kubernetes
### สถาปัตยกรรม Container Orchestration และการควบคุมผ่าน kubectl
**สัปดาห์ที่ 11**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมาร้านอาหารขนาดใหญ่ และแผนภาพเส้นทางพอร์ต
2. ทำไมองค์กรขนาดใหญ่ถึงต้องการ Kubernetes (K8s)?
3. สถาปัตยกรรมระบบ: Control Plane vs Worker Nodes *(ระดับแนวคิด - Conceptual / Optional)*
4. วัตถุพื้นฐานใน K8s: Pods, Deployments, Services และ Health Probes *(ระดับแนวคิด)*
5. การเขียน Manifests ด้วยภาษา YAML และคำสั่ง `kubectl`
6. เปรียบเทียบ: Google Cloud Run vs Google Kubernetes Engine (GKE)
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมา "ร้านอาหารขนาดใหญ่"
* **Control Plane:** **"ผู้จัดการร้าน"** คอยรับคำสั่ง จดสถานะร้าน และตรวจว่าพนักงานครบตามเป้าหรือไม่
* **Worker Node:** **"ห้องครัวจริง"** (เครื่องเซิร์ฟเวอร์ที่รันงาน)
* **Pod:** **"สถานีทำงานย่อย"** ที่มี Container อยู่ข้างใน
* **Deployment:** **"ใบสั่งงานคุมกำลังพล"** เช่น ต้องมีพนักงาน 3 คนเสมอ หากหายไป 1 คนให้หาคนใหม่แทนทันที (Self-Healing)
* **Service:** **"เคาน์เตอร์รับออเดอร์หน้าร้าน"** ที่มีเบอร์ติดต่อคงที่ ไม่ต้องจำเบอร์พนักงานแต่ละคน
---

## แผนภาพเส้นทางพอร์ตแบบเส้นตรง (Port Mapping)
```text
[เบราว์เซอร์เครื่องนิสิต] ──> [kubectl port-forward] ──> [Service (ClusterIP)] ──> [Pod / Container]
   localhost:8080               แมป 8080 -> 80               port: 80             containerPort: 8080
```
* **Label Selector:** ป้ายชื่อที่ใช้จับคู่ให้ `Service` รู้ว่าจะส่งทราฟฟิกไปยัง `Pod` ชุดใด (เช่น `app: devops-app`)
* **หน่วยทรัพยากร:** `1000m` = 1 CPU (ดังนั้น `200m` = 0.2 CPU), `128Mi` = หน่วยความจำ 128 Mebibytes
---

## ปัญหาเมื่อระบบมี Container นับร้อยตัว
* ถ้า Container พัง ใครเป็นคนสั่ง Restart ให้ใหม่?
* ถ้าคนเข้าใช้งานเพิ่มขึ้น ใครเป็นคนขยาย (Scale) จำนวน Container?
* การกระจาย Traffic (Load Balancing) ข้ามเซิร์ฟเวอร์หลายเครื่องทำอย่างไร?
* **Kubernetes (K8s):** คือระบบอัตโนมัติสำหรับจัดการ ดูแล สเกล และซ่อมแซม Containerized Applications ระดับ Production
---

## สถาปัตยกรรมของ Kubernetes *(ระดับแนวคิด - Conceptual / Optional)*
```text
[Control Plane (Master)]
  ├── API Server (จุดรับคำสั่ง kubectl)
  ├── Etcd (ฐานข้อมูลเก็บสถานะคลัสเตอร์)
  ├── Scheduler (เลือกโหนดให้ Pod ลงไปรัน)
  └── Controller Manager (รักษาสถานะให้ตรงกับที่ต้องการ)
        │
        ▼ (สื่อสารไปยังเครื่องแม่ข่าย)
[Worker Nodes]
  ├── Kubelet (เอเจนต์คอยคุมคอนเทนเนอร์บนโหนด)
  ├── Kube-proxy (จัดการระบบเครือข่าย)
  └── Container Runtime (เช่น containerd)
        └── [ Pod: Container A + Container B ]
```
---

## วัตถุพื้นฐานที่ต้องรู้จัก
* **Pod:** หน่วยย่อยที่สุดใน K8s (เป็นที่อยู่ของ 1 หรือมากกว่า 1 คอนเทนเนอร์ที่ใช้เน็ตเวิร์กร่วมกัน)
* **Deployment:** ตัวควบคุมการอัปเดตและจำนวนสำเนา (Replicas) ของ Pods (เช่น สั่งให้รัน 3 สำเนาเสมอ ถ้า Pod ไหนตาย ให้สร้างใหม่ทันที)
* **Service:** ตัวแทนทางเครือข่ายและ Load Balancer ที่มี IP และ DNS ถาวร เพื่อให้ผู้ใช้ภายนอกเข้าถึงกลุ่ม Pods ได้
* **Health Probes *(ระดับแนวคิด)*:** **Liveness Probe** (ตรวจว่าค้างหรือไม่ เพื่อสั่งรีสตาร์ต) และ **Readiness Probe** (ตรวจความพร้อมก่อนส่งทราฟฟิกเข้า)
---

## เปรียบเทียบ: Google Cloud Run vs Google Kubernetes Engine (GKE)
| หัวข้อเปรียบเทียบ | Google Cloud Run (Serverless) | Google Kubernetes Engine (GKE) |
| :--- | :--- | :--- |
| **ความซับซ้อนในการดูแล** | ต่ำมาก ไม่ต้องดูแล Cluster หรือ Node | สูง ต้องดูแล Node, Network และ YAML Manifests |
| **ความยืดหยุ่น** | เหมาะกับ Web API / Microservices ทั่วไป | ยืดหยุ่นสูง รองรับระบบขนาดใหญ่ที่มีข้อกำหนดซับซ้อน |
| **การคิดค่าใช้จ่าย** | จ่ายตามการใช้งานจริง (Scale to Zero ได้) | จ่ายค่าเครื่อง Worker Nodes ที่เปิดรอไว้ตลอดเวลา |
| **ความเหมาะสมสำหรับทีมเริ่มต้น** | **แนะนำเป็นตัวเลือกแรก** (ใช้เวลาตั้งค่าน้อย) | ใช้เมื่อระบบเติบโตมากและต้องการควบคุมละเอียดระดับคลัสเตอร์ |