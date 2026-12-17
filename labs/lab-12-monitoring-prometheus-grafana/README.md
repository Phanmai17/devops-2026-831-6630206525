# Lab 12: Application Monitoring with Prometheus & Grafana (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจหลักการของ Time-Series Metrics และกลไก Pull-based Scraping ของ Prometheus
2. รันระบบมอนิเตอร์ระดับองค์กร (Prometheus + Grafana) ผ่าน Docker Compose บน Docker Desktop สำหรับ Windows
3. เชื่อมต่อ Data Source และเขียน PromQL เพื่อดึงข้อมูล Metrics ของระบบ
4. สร้าง Dashboard และ Visualization บน Grafana เพื่อติดตามอัตราคำขอ (Request Rate) ของระบบผ่านคำสั่ง `rate(prometheus_http_requests_total[1m])`

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10 นาที)
1. **ทำไมในเบราว์เซอร์พิมพ์ `http://localhost:9090` แต่ใน Grafana ต้องพิมพ์ `http://prometheus:9090`?**
   - เมื่อนิสิตเปิดเบราว์เซอร์บน **เครื่อง Windows** เครื่องจะมองเห็นพอร์ตที่เปิดออกมาเป็น `localhost:9090`
   - แต่โปรแกรม **Grafana** รันอยู่ภายใน **Docker Container** บนเครือข่ายจำลองชื่อ `monitoring-network` หากกรอก `localhost:9090` ใน Grafana มันจะพยายามเรียกหาตัวมันเองและเชื่อมต่อไม่สำเร็จ จึงต้องใช้ชื่อ Service ภายใน Docker (`http://prometheus:9090`) แทน
2. **ทำไมต้องครอบ `prometheus_http_requests_total` ด้วย `rate(...[1m])`?**
   - ค่า `prometheus_http_requests_total` เป็นชนิด **Counter** (เปรียบเสมือนเลขไมล์รถที่เพิ่มขึ้นเรื่อยๆ) การใส่ `rate(...[1m])` คือการแปลงให้เป็น **อัตราความเร็วต่อวินาที** เฉลี่ยในช่วง 1 นาทีล่าสุด เพื่อให้เห็นแนวโน้มการใช้งานจริงบนกราฟ

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: สร้างโฟลเดอร์ Monitoring Configuration (`monitoring-lab/`) ในเครื่อง**
* **คำชี้แจง:** แล็บนี้เป็นการฝึกติดตั้งและตั้งค่าระบบ Observability ระดับองค์กร นิสิตสร้างโฟลเดอร์ `monitoring-lab/` ในเครื่องเพื่อเขียนไฟล์ `prometheus.yml` และ `docker-compose.monitoring.yml` ด้วยตนเอง เพื่อทำความเข้าใจการเชื่อมต่อระหว่าง Data Source และ Dashboard บน Docker Desktop

---

## ขั้นตอนการปฏิบัติการ

### 1. โครงสร้างโฟลเดอร์และไฟล์คอนฟิก
เปิด Windows Terminal (PowerShell) สร้างโฟลเดอร์แล็บ:
```powershell
mkdir monitoring-lab
cd monitoring-lab
mkdir monitoring
code .
```

#### ไฟล์ `monitoring/prometheus.yml`:
กำหนดให้ Prometheus ไปดึงข้อมูล Metrics ทุกๆ 5 วินาที:
```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  # ตัวอย่างการเพิ่ม Target สำหรับแอปพลิเคชันภายนอก (ปิดคอมเมนต์ไว้ก่อนเพราะในแล็บนี้ยังไม่ได้รัน container ชื่อ api)
  # หากเปิดใช้งานโดยยังไม่มี container ชื่อ api หน้า Status -> Targets จะแสดงสถานะ DOWN (สีแดง)
  # - job_name: 'devops-api'
  #   metrics_path: '/metrics'
  #   static_configs:
  #     - targets: ['api:8080']
```

#### ไฟล์ `docker-compose.monitoring.yml`:
จัดการรัน Prometheus และ Grafana พร้อมตั้งค่า Network และ Volume:
```yaml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus:v2.49.1
    container_name: devops-prometheus
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"
    networks:
      - monitoring-network

  grafana:
    image: grafana/grafana:10.3.3
    container_name: devops-grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    depends_on:
      - prometheus
    networks:
      - monitoring-network

networks:
  monitoring-network:
    driver: bridge
```

---

### 2. สั่งรัน Monitoring Stack บน Docker Desktop ผ่าน PowerShell

```powershell
# สั่งรันทุก Service ในโหมด Background
docker compose -f docker-compose.monitoring.yml up -d

# ตรวจสอบสถานะการทำงาน
docker compose -f docker-compose.monitoring.yml ps
```
* ทั้ง `devops-prometheus` และ `devops-grafana` ต้องมีสถานะเป็น `Up`

---

### 3. ตรวจสอบหน้าเว็บ Prometheus บน Windows
1. เปิดเบราว์เซอร์ (Edge หรือ Chrome) เข้าสู่:
   ```text
   http://localhost:9090
   ```
2. ไปที่เมนู **Status -> Targets**
3. ตรวจสอบว่า target `prometheus` แสดงสถานะเป็น **UP (สีเขียว)**
4. ทดสอบพิมพ์คำสั่ง Expression ในหน้า Graph:
   ```text
   prometheus_http_requests_total
   ```
   แล้วคลิก **Execute** จะเห็นข้อมูลตัวเลข Time-series metrics เริ่มถูกบันทึก

---

### 4. ตั้งค่า Dashboard และสร้างกราฟบน Grafana
1. เปิดเบราว์เซอร์เข้าสู่หน้าเว็บ Grafana:
   ```text
   http://localhost:3000
   ```
2. ล็อกอินด้วย Username: `admin` และ Password: `admin` (ระบบจะให้ตั้งรหัสผ่านใหม่ ให้กด Skip หรือตั้งรหัสตามต้องการ)
3. **เชื่อมต่อ Prometheus Data Source:**
   * ไปที่แถบเมนูซ้ายมือ เลือก **Connections -> Data sources**
   * คลิกปุ่ม **Add data source** -> เลือก **Prometheus**
   * ในช่อง Prometheus server URL ให้ใส่ชื่อ Service ภายใน Docker Network (ห้ามใส่ `localhost:9090` เพราะ Grafana อยู่ใน Container คนละตัวกับเครื่อง Windows):
     ```text
     http://prometheus:9090
     ```
   * เลื่อนลงล่างสุด คลิกปุ่ม **Save & test** (ต้องขึ้นข้อความสีเขียวว่า `Successfully queried the Prometheus API.`)

4. **สร้าง Dashboard ติดตามระบบ:**
   * ไปที่เมนู **Dashboards -> New -> New Dashboard**
   * คลิก **Add visualization** -> เลือก Data source เป็น **Prometheus**
   * ในช่อง PromQL Query ให้ใส่:
     ```promql
     rate(prometheus_http_requests_total[1m])
     ```
   * เลือก Panel Type เป็น **Time series**
   * คลิกปุ่ม **Apply** ที่มุมบนขวา
   * บันทึก Dashboard โดยตั้งชื่อว่า `DevOps System Metrics`

---

### 5. การปิดระบบเมื่อเสร็จสิ้น
```powershell
docker compose -f docker-compose.monitoring.yml down
```

---

## งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอเว็บเบราว์เซอร์บน Windows แสดง:
1. หน้า Grafana Dashboard ที่มีกราฟ Time-series metrics กำลังเคลื่อนไหวอย่างชัดเจน
2. หน้าต่าง Windows Terminal แสดงสถานะ `docker compose ps`
