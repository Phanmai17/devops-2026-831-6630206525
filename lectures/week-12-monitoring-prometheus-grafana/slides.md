---
marp: true
theme: default
paginate: true
header: "03659331-66: Monitoring & Observability"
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
# 03659331-66: Monitoring & Observability
### การตรวจวัดสถานะระบบ ตัวชี้วัด Time-Series และแดชบอร์ด Grafana
**สัปดาห์ที่ 12**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมาไฟเตือนหน้าปัด เลขไมล์ เกจน้ำมัน และค่า p95
2. Monitoring vs Observability และเสาหลัก 3 ต้น (Metrics, Logs, Traces)
3. กรอบแนวคิดหลัก: Google SRE Four Golden Signals
4. สถาปัตยกรรม Prometheus (Time-Series Database & Scraping)
5. การเขียนคิวรี PromQL พื้นฐาน (`rate()`) และขั้นสูง *(ระดับแนวคิด)*
6. การสร้าง Visualization Dashboard บน Grafana และเครือข่าย Docker
---

## พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมาเปรียบเทียบ
* **Monitoring:** **"ไฟเตือนบนหน้าปัดรถยนต์"** (บอกให้รู้ว่ารถกำลังมีปัญหา)
* **Observability:** **"เครื่องสแกน OBD ของช่าง"** (ดูข้อมูลภายในเพื่อหาสาเหตุว่าพังจากจุดใด)
* **Counter:** **"เลขไมล์รถยนต์"** (เพิ่มขึ้นเรื่อยๆ) ต้องครอบด้วย `rate()` เพื่อให้ได้ **"ความเร็ว (คำขอต่อวินาที)"**
* **Gauge:** **"เกจวัดระดับน้ำมัน"** (ขึ้นลงได้ตลอดเวลา เช่น RAM หรือจำนวนผู้ใช้ปัจจุบัน)
* **Percentile (p95) vs ค่าเฉลี่ย:** ลูกค้า 9 คนรอ 1 นาที แต่ 1 คนรอ 100 นาที ค่าเฉลี่ยดูปกติ (10.9 นาที) แต่ p95 จะฟ้องปัญหาทันที
---

## Monitoring vs Observability
* **Monitoring:**
  - บอกว่า **"เกิดอะไรขึ้น?"** (ระบบรันอยู่ไหม? พังหรือยัง?)
  - ตอบโจทย์ Unknowns ที่เราคาดเดาไว้ล่วงหน้า (Known-Unknowns)
* **Observability:**
  - บอกว่า **"ทำไมมันถึงเกิดสิ่งนั้นขึ้น?"** และพาเราไปหาสาเหตุที่แท้จริง
  - ทำความเข้าใจระบบที่ซับซ้อนจากข้อมูลขาออก 3 ชนิด (Metrics, Logs, Traces)
---

## The 4 Golden Signals (กรอบแนวคิดหลักของสัปดาห์นี้)
ในการมอนิเตอร์ Web Service ให้ยึด 4 ตัวชี้วัดหลักนี้เป็นแนวทางเริ่มต้น:
1. **Latency (ความหน่วง):** ระยะเวลาที่ใช้ตอบสนอง Request (ms)
2. **Traffic (ปริมาณการใช้งาน):** เช่น จำนวน Request ต่อวินาที (RPS)
3. **Errors (อัตราความผิดพลาด):** สัดส่วนของคำขอที่ส่งผลลัพธ์เป็น 5xx
4. **Saturation (ความอิ่มตัว):** ทรัพยากรระบบที่ถูกใช้ไป (CPU %, RAM %, Disk IO)

*หมายเหตุ: กรอบแนวคิด RED / USE Method และสูตร `histogram_quantile()` สำหรับคำนวณ p95 จัดอยู่ใน **ระดับแนวคิด (Conceptual / Optional)***
---

## สถาปัตยกรรม Prometheus & Grafana และการเชื่อมต่อใน Docker
```text
[Web Application / Prometheus]
    │ expose endpoint: /metrics
    ▼
[Prometheus Server] ──(ดึงข้อมูลทุก 5 วินาทีแบบ Pull Model)──> [Time-Series Database]
    ▲
    │ Grafana เชื่อมต่อผ่านชื่อ Service ใน Docker Network: http://prometheus:9090
    │ (ส่วนเบราว์เซอร์บนเครื่อง Windows เปิดดูผ่าน http://localhost:9090)
[Grafana Dashboard] ──> ยิงคำสั่ง PromQL พื้นฐาน เช่น rate(...) เพื่อวาดกราฟ Real-time
```