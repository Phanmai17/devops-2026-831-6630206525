# Week 12: Observability: Metrics with Prometheus & Grafana

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **แยกแยะความแตกต่างระหว่าง Monitoring (การเฝ้าระวัง) และ Observability (การสังเกตการณ์ระบบ)** ผ่าน 3 เสาหลัก (Metrics, Logs, Traces)
2. **เข้าใจกลไกการเก็บข้อมูลของ Prometheus (Pull-based Scraper):** การทำงานของ Target Scrape, Time-Series Database (TSDB) และ Exporters
3. **จำแนกประเภทของ Prometheus Metrics:** Counter, Gauge, Histogram, และ Summary
4. **ประยุกต์ใช้กรอบแนวคิดหลัก Google SRE 4 Golden Signals** (Latency, Traffic, Errors, Saturation) และรู้จักแนวคิดเสริมอย่าง USE Method และ RED Method
5. **เขียนคำสั่ง PromQL พื้นฐาน** (`rate()`, `sum by()`) เพื่อสร้าง Dashboard ใน Grafana และเข้าใจแนวคิดของ `histogram_quantile()` ในระดับแนวคิด

---

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)

### 2.1 อุปมาเปรียบเทียบ: Monitoring, Observability และชนิดของ Metrics
- **Monitoring vs Observability:**
  - **Monitoring:** เปรียบเสมือน **"ไฟเตือนบนหน้าปัดรถยนต์"** (เช่น ไฟรูปเครื่องยนต์ติด = รู้ว่าระบบกำลังมีปัญหา)
  - **Observability:** เปรียบเสมือน **"เครื่องสแกนข้อมูลเครื่องยนต์ของช่าง (OBD)"** ที่สามารถเปิดดูกราฟอุณหภูมิ รอบเครื่อง และรหัสข้อผิดพลาด (Metrics, Logs, Traces) เพื่อสืบค้นว่าปัญหาเกิดจากสาเหตุใด
- **Counter vs Gauge:**
  - **Counter:** เปรียบเสมือน **"เลขไมล์รถยนต์"** ที่เพิ่มขึ้นเรื่อยๆ ไม่มีวันลดลง ดังนั้นการดูเลขไมล์สะสมอย่างเดียวไม่บอกว่ารถกำลังวิ่งเร็วแค่ไหน จึงต้องครอบด้วยฟังก์ชัน `rate()` เพื่อคำนวณเป็น **"ความเร็ว (กม./ชม. หรือ Requests ต่อวินาที)"**
  - **Gauge:** เปรียบเสมือน **"เกจวัดระดับน้ำมันหรือเข็มวัดความร้อน"** ที่สามารถเพิ่มขึ้นหรือลดลงได้ตลอดเวลา
- **Percentile (p95) กับค่าเฉลี่ย (Average):** สมมติลูกค้า 9 คนรอคิวร้านอาหารคนละ 1 นาที แต่มีลูกค้า 1 คนรอนานถึง 100 นาที ค่าเฉลี่ยจะอยู่ที่ 10.9 นาที (ดูเหมือนไม่ช้ามาก) แต่ค่า **p95** จะสะท้อนทันทีว่ามีกลุ่มผู้ใช้งานที่ต้องรอนานผิดปกติ

---

## 3. Monitoring vs Observability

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

## 4. สถาปัตยกรรมของ Prometheus & Grafana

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

## 5. ชนิดของ Metrics ใน Prometheus

```text
1. Counter (ตัวนับที่เพิ่มขึ้นเรื่อยๆ เหมือนเลขไมล์รถ ห้ามลดลง เว้นแต่ระบบรีสตาร์ต):
   • เช่น: http_requests_total (นับจำนวนคำขอที่เข้ามา)
   • ต้องใช้ร่วมกับ rate() เพื่อหาความเร็วต่อวินาทีเสมอ

2. Gauge (ค่าที่ขึ้นลงได้ตลอดเวลา เหมือนเกจวัดระดับน้ำมัน):
   • เช่น: node_memory_usage_bytes, active_db_connections

3. Histogram [ระดับแนวคิด - Conceptual / Optional] (การแจกแจงความถี่เป็นช่องๆ หรือ Buckets):
   • เช่น: http_request_duration_seconds_bucket (เวลาที่ใช้ตอบสนอง)
   • ใช้คำนวณค่า Percentile เช่น p95, p99 ได้อย่างแม่นยำ

4. Summary [ระดับแนวคิด - Conceptual / Optional] (คล้าย Histogram แต่คำนวณ Quantiles ฝั่ง Client)
```

---

## 6. กรอบแนวคิดการวัดผลหลัก: Google SRE 4 Golden Signals

เพื่อไม่ให้เกิดภาระการจำกรอบแนวคิดที่ซ้ำซ้อน รายวิชานี้ใช้ **Google SRE 4 Golden Signals** เป็นกรอบหลักในการเฝ้าติดตาม Web Service:
1. **Latency (ความหน่วง):** ระยะเวลาที่ใช้ตอบสนองคำขอ (Response Time)
2. **Traffic (ปริมาณการใช้งาน):** อัตราทราฟฟิกคำขอต่อวินาที (Requests per Second - RPS)
   ```promql
   sum(rate(http_requests_total[5m]))
   ```
3. **Errors (อัตราความผิดพลาด):** อัตราคำขอที่เกิดข้อผิดพลาด (เช่น HTTP 5xx)
   ```promql
   sum(rate(http_requests_total{status=~"5.."}[5m]))
   ```
4. **Saturation (ความอิ่มตัว):** ระดับการใช้ทรัพยากรระบบที่ใกล้เต็มขีดจำกัด (เช่น CPU %, RAM %, คิวงานรอประมวลผล)

### กรอบแนวคิดเสริมและ PromQL ขั้นสูง — ระดับแนวคิด (Conceptual / Optional)
> **หมายเหตุ:** เนื้อหาส่วนนี้เป็นการต่อยอดเชิงแนวคิดเพื่อใช้อ่านเอกสารและแดชบอร์ดในองค์กร ไม่จำเป็นต้องเขียนสูตร `histogram_quantile` ด้วยตนเองในระดับเริ่มต้น

* **RED Method (สำหรับ Web APIs):** วัด **R**ate (ปริมาณคำขอ), **E**rrors (ข้อผิดพลาด), **D**uration (ระยะเวลาตอบสนอง เช่น p95)
  ```promql
  # ตัวอย่างสูตรคำนวณ p95 Latency (ระดับแนวคิด - Conceptual / Optional)
  histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))
  ```
* **USE Method (สำหรับ Infrastructure / Hardware):** วัด **U**tilization (การใช้งาน %), **S**aturation (คิวงานล้น), **E**rrors (ข้อผิดพลาดฮาร์ดแวร์)

---

## 7. การสร้าง Expose Endpoint ใน FastAPI (`/metrics`)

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

## 8. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. ทำไมเราจึงไม่ควรนำค่า Counter (เช่น `http_requests_total`) มาพลอตกราฟตรงๆ แต่ต้องครอบด้วยฟังก์ชัน `rate()` เสมอ?
2. ในการวิเคราะห์ Latency ของระบบ ทำไมการดูค่า **Percentile 95 (p95) หรือ Percentile 99 (p99)** ถึงสะท้อนปัญหาจริงของผู้ใช้ได้ดีกว่าค่าเฉลี่ย (Average)?
3. อธิบายข้อดีของโมเดล Pull (ที่ Prometheus เดินไปดึงข้อมูลเอง) เทียบกับโมเดล Push (ที่แอปยิงข้อมูลไปหาเซิร์ฟเวอร์)
