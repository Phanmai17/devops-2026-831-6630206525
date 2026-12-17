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

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (15-20 นาที)

### 2.1 อุปมาเปรียบเทียบ: Kubernetes กับ "ระบบจัดการร้านอาหารขนาดใหญ่"
เพื่อให้เห็นภาพการทำงานขององค์ประกอบใน Kubernetes ได้ชัดเจน สามารถเปรียบเทียบได้ดังนี้:
- **Control Plane (สมองของคลัสเตอร์):** เปรียบเสมือน **"ผู้จัดการร้าน"** ที่คอยรับคำสั่ง จดบันทึกสถานะร้าน จัดสรรงาน และคอยตรวจว่าจำนวนพนักงานครบตามที่กำหนดหรือไม่
- **Worker Node:** เปรียบเสมือน **"ห้องครัวหรือเครื่องเซิร์ฟเวอร์จริง"** ที่ใช้ปฏิบัติงาน
- **Pod:** เปรียบเสมือน **"สถานีทำงานย่อยของพนักงาน"** ที่มี Container ทำงานอยู่ข้างใน
- **Deployment:** เปรียบเสมือน **"ใบสั่งงานคุมกำลังพล"** เช่น กำหนดว่าต้องมีพนักงานทำอาหารประจำการ 3 คนเสมอ หากคนใดหายไป ระบบจะเรียกคนใหม่มาแทนทันที (Self-Healing)
- **Service:** เปรียบเสมือน **"เคาน์เตอร์รับออเดอร์หน้าร้านที่มีเบอร์ติดต่อคงที่"** ลูกค้าติดต่อผ่านเคาน์เตอร์กลางโดยไม่ต้องจำหมายเลขของพนักงานแต่ละคนซึ่งอาจเปลี่ยนแปลงได้ตลอดเวลา

### 2.2 แผนภาพเส้นทางพอร์ตแบบเส้นตรง (Port Mapping) และหน่วยทรัพยากร
ในการเชื่อมต่อเข้าถึงแอปพลิเคชันภายใน Kubernetes ทราฟฟิกจะวิ่งผ่านพอร์ตตามลำดับดังนี้:

```text
[เบราว์เซอร์เครื่องนิสิต] ──> [port-forward] ──> [Service (ClusterIP)] ──> [Pod / Container]
   http://localhost:8080        แมป 8080 -> 80           port: 80             targetPort / containerPort: 8080
```

- **Label Selector (ป้ายชื่อจับคู่):** Service รู้ว่าจะส่งทราฟฟิกไปที่ Pod กลุ่มใดจากการจับคู่ป้ายชื่อ `app: fastapi-app` ให้ตรงกันระหว่าง `Service` กับ `Pod`
- **หน่วยทรัพยากร:** `cpu: "1000m"` เท่ากับ 1 แกน CPU (ดังนั้น `200m` คือ 0.2 CPU) และ `memory: "128Mi"` คือหน่วยความจำ 128 เมกะไบต์ฐานสอง (Mebibytes)

---

## 3. ทำไมต้องใช้ Kubernetes (K8s)?

เมื่อระบบเติบโตจาก 1-2 Containers กลายเป็นหลายร้อย Containers บนเซิร์ฟเวอร์หลายสิบเครื่อง มนุษย์ไม่สามารถเข้าไปเฝ้าได้ตลอด 24 ชั่วโมง:

```text
  สิ่งที่ Kubernetes จัดการให้อัตโนมัติ:
  • Service Discovery & Load Balancing: จัดสรรทราฟฟิกไปยัง Pods ที่พร้อมใช้งาน
  • Self-Healing: ถ้า Container หรือ Node ดับ K8s จะสร้างตัวใหม่ทดแทนทันที
  • Automated Rollouts & Rollbacks: ทยอยอัปเดตเวอร์ชันใหม่โดยระบบไม่ดับ
  • Horizontal Pod Autoscaler (HPA) [ระดับแนวคิด - Conceptual / Optional]: เพิ่มจำนวน Pod เมื่อ CPU/RAM พุ่งสูง
```

---

## 4. สถาปัตยกรรมของ Kubernetes (K8s Architecture) — ระดับแนวคิด (Conceptual / Optional)

> **หมายเหตุ:** รายละเอียดองค์ประกอบภายในทั้ง 7 ส่วนของ Control Plane และ Worker Nodes มุ่งเน้นให้ผู้เรียนเข้าใจภาพรวมหน้าที่เชิงแนวคิดเท่านั้น ไม่จำเป็นต้องตั้งค่าหรือบริหารจัดการองค์ประกอบเหล่านี้ด้วยตนเองในระดับเริ่มต้น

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

## 5. ลำดับชั้นของ Kubernetes Objects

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
| **ConfigMap / Secret** | *(ระดับแนวคิด - Conceptual / Optional)* แยก Environment Variables และ Password ออกจาก Image เพื่อความยืดหยุ่น |

### Health Checks ใน Kubernetes — ระดับแนวคิด (Conceptual / Optional)
- **Liveness Probe:** ตรวจสอบว่าโปรแกรมภายใน Container ยังทำงานอยู่หรือไม่ (ไม่ค้าง) หากตรวจสอบไม่ผ่าน Kubernetes จะสั่ง **รีสตาร์ต Container ใหม่** อัตโนมัติ
- **Readiness Probe:** ตรวจสอบว่าโปรแกรมพร้อมรับทราฟฟิกจากผู้ใช้แล้วหรือยัง (เช่น โหลดข้อมูลหรือต่อฐานข้อมูลเสร็จแล้ว) หากยังไม่ผ่าน Service จะ **ยังไม่ส่งทราฟฟิก** เข้ามาที่ Pod นั้นชั่วคราวโดยไม่สั่งรีสตาร์ต

---

## 6. ตัวอย่าง Kubernetes Manifests (`deployment-and-service.yaml`)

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

## 7. คำสั่ง `kubectl` ที่จำเป็นในชีวิตจริง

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

## 8. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดเราจึงไม่ควรสร้าง `Pod` ตรงๆ แต่ควรสร้างผ่าน `Deployment` เสมอในระบบ Production?
2. หากเราสั่ง `kubectl delete pod <pod-name>` ไป 1 ตัว ทำไมไม่กี่วินาทีต่อมาจึงมี Pod ใหม่ถูกสร้างขึ้นมาแทนที่ทันที? (อธิบายผ่านกลไก Desired State)
3. *(ระดับแนวคิด)* ความแตกต่างระหว่าง `Liveness Probe` (การสั่งรีสตาร์ตเมื่อโปรแกรมค้าง) และ `Readiness Probe` (การคัดกรองความพร้อมก่อนรับทราฟฟิก) ใน Kubernetes คืออะไร?
