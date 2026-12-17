# Week 13: Centralized Logging, Structured Logging & Alerting

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจข้อจำกัดของการเก็บ Log แบบดั้งเดิมในยุค Container** และหลักการส่ง Log ออกทาง Standard Output (`stdout` / `stderr`)
2. **วิเคราะห์ข้อจำกัดของ Unstructured Text Logs** และเปลี่ยนผ่านสู่มาตรฐาน **Structured JSON Logging**
3. **เลือกใช้ระดับของ Log (Log Levels)** ได้อย่างเหมาะสมกับสภาพแวดล้อมการพัฒนาและการใช้งานจริง (Production)
4. **เข้าใจสถาปัตยกรรมของ Centralized Logging Pipeline:** Application (`stdout`) -> Cloud Agent -> Central Storage (Google Cloud Logging) -> Query & Alerting
5. **ตั้งค่า Alerting Policy อย่างมีประสิทธิภาพ** เพื่อป้องกันปัญหา Alert Fatigue และเข้าใจภาพรวมเชิงแนวคิดของ Distributed Tracing (ความรู้เสริม)

---

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (Foundations & Analogies)

ก่อนเริ่มเขียนระบบ Logging นิสิตควรทำความเข้าใจหลักการพื้นฐาน 2 ประการผ่านการเปรียบเทียบดังนี้:

1. **เหตุใดจึงห้ามเขียน Log ลงไฟล์ในคอนเทนเนอร์ (Ephemeral Container & `stdout`):**
   * คอนเทนเนอร์บนระบบคลาวด์ (เช่น Google Cloud Run หรือ Kubernetes) มีลักษณะเป็นหน่วยประมวลผลชั่วคราว (Ephemeral) ที่ถูกสร้างขึ้นและปิดตัวลงตลอดเวลาตามปริมาณผู้ใช้ หากโปรแกรมเขียนบันทึกไว้ในไฟล์ภายในเครื่องคอนเทนเนอร์ เมื่อคอนเทนเนอร์ดับลงไฟล์เหล่านั้นจะสูญหายทันที
   * **อุปมาเปรียบเทียบ:** คอนเทนเนอร์เปรียบเสมือน **"พนักงานชั่วคราวที่เปลี่ยนกะตลอดเวลา"** หากพนักงานจดบันทึกเหตุการณ์ไว้ในสมุดส่วนตัว (ไฟล์ในคอนเทนเนอร์) เมื่อออกกะสมุดนั้นจะหายไป แต่หากพนักงานพูดรายงานเหตุการณ์ผ่าน **"วิทยุสื่อสารไปยังศูนย์กลาง"** (การพิมพ์ออก `stdout` / `stderr`) ศูนย์ควบคุม (Google Cloud Logging) จะบันทึกข้อมูลทั้งหมดไว้ให้โดยอัตโนมัติไม่สูญหาย

2. **เหตุใดต้องใช้ Structured JSON Log แทนข้อความธรรมดา:**
   * **อุปมาเปรียบเทียบ:** ข้อความ Log ธรรมดา (Unstructured Log) เปรียบเสมือน **"สมุดจดแบบเรียงความ"** ที่เขียนข้อความต่อกันเป็นประโยคยาวๆ เวลาเกิดปัญหาผู้ดูแลระบบต้องไล่อ่านเองทีละบรรทัด ในขณะที่ Structured JSON Log เปรียบเสมือน **"ตารางแบบฟอร์มที่มีช่องข้อมูลชัดเจน"** (เช่น ช่องเวลา, ช่องระดับความรุนแรง, ช่องรหัสผู้ใช้, ช่องข้อความ) ทำให้ระบบค้นหาสามารถกดกรอง (Filter) และจัดทำดัชนี (Indexing) ได้ภายในเสี้ยววินาที

---

## 3. Unstructured vs Structured Logging

ในระบบดั้งเดิม นักพัฒนามักใช้คำสั่ง `print()` แบบข้อความธรรมดา:

```text
[ไม่ผ่าน] Unstructured Log (ยากต่อการค้นหาและวิเคราะห์):
2026-11-27 10:15:20 ERROR User 104 failed to checkout with payment gateway timeout

- ปัญหา: คอมพิวเตอร์ไม่เข้าใจโครงสร้างของประโยค หากต้องการกรองเฉพาะ user 104 ต้องเขียน Regex ซับซ้อนและค้นหาช้า
-------------------------------------------------------------------------------------
[ผ่าน] Structured JSON Log (มาตรฐานสากลระดับ Production):
{
  "timestamp": "2026-11-27T10:15:20.123Z",
  "severity": "ERROR",
  "service": "order-service",
  "environment": "production",
  "user_id": 104,
  "action": "checkout",
  "error": "PaymentGatewayTimeout",
  "message": "Payment processing timed out after 5000ms"
}

- ข้อดี: ระบบค้นหา (Google Cloud Logging) สามารถกรองด้วยคีย์ severity="ERROR" หรือ user_id=104 ได้ทันที
```

---

## 4. ตารางระดับของ Log (Log Levels) และการเลือกใช้งาน

การกำหนดระดับความรุนแรงของ Log อย่างถูกต้องช่วยแยกแยะเหตุการณ์ปกติออกจากเหตุการณ์วิกฤต และช่วยควบคุมค่าใช้จ่ายพื้นที่จัดเก็บบนคลาวด์:

| ระดับ (Log Level) | ความหมาย | ตัวอย่างเหตุการณ์ | การใช้งานบน Production |
| :--- | :--- | :--- | :--- |
| **DEBUG** | ข้อมูลละเอียดสำหรับไล่ตรวจโค้ดทีละบรรทัด | ค่าตัวแปรภายในฟังก์ชัน, คำสั่ง SQL เต็มรูปแบบ | **ไม่ควรเปิดใช้งาน** เพราะปริมาณข้อมูลมหาศาลและสิ้นเปลืองค่าใช้จ่าย |
| **INFO** | เหตุการณ์การทำงานปกติของระบบ | ระบบเริ่มทำงานสำเร็จ, ผู้ใช้เข้าสู่ระบบสำเร็จ | เปิดใช้งานเป็นค่าเริ่มต้น (Default) |
| **WARNING** | เหตุการณ์ผิดปกติเล็กน้อยที่ระบบยังทำงานต่อได้ | พื้นที่ดิสก์ใกล้เต็ม, เรียกใช้งาน URL ที่ไม่มีอยู่ (HTTP 404) | เปิดใช้งานเพื่อเฝ้าระวังก่อนลุกลามเป็นปัญหาใหญ่ |
| **ERROR** | ข้อผิดพลาดที่ทำให้การทำงานบางอย่างล้มเหลว | หารด้วยศูนย์, เชื่อมต่อฐานข้อมูลไม่ได้, เกิด HTTP 500 | เปิดใช้งานและผูกระบบแจ้งเตือน (Alerting) |
| **CRITICAL** | วิกฤตร้ายแรงที่ทำให้ทั้งระบบหยุดทำงาน | บริการหลักล่มไม่สามารถให้บริการผู้ใช้ได้เลย | เปิดใช้งานและแจ้งเตือนผู้ดูแลระบบทันที |

---

## 5. ตัวอย่างการเขียน Structured JSON Logger ใน Python

ตัวอย่างโค้ดพื้นฐานสำหรับจัดรูปแบบ Log ของ Python ให้เป็น JSON และส่งออกทาง `stdout` (เพื่อให้ Docker และ Google Cloud Run ดักจับส่งเข้าศูนย์กลางได้อัตโนมัติ):

```python
import logging
import json
import sys
from datetime import datetime, timezone

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "severity": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "service": "sample-api"
        }
        if record.exc_info:
            log_record["stack_trace"] = self.formatException(record.exc_info)
        return json.dumps(log_record, ensure_ascii=False)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())

logger = logging.getLogger("api_logger")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

logger.info("Application started successfully")
```

---

## 6. Centralized Logging & Alert Fatigue

1. **Centralized Logging Pipeline:**
   `Application (stdout/stderr)` -> `Cloud Agent` -> `Google Cloud Logging` -> `Logs Explorer (Query & Filter)` -> `Alerting Policy (Email / Notification)`
2. **การป้องกันปัญหา Alert Fatigue:**
   * **Alert Fatigue** คือภาวะที่ระบบส่งการแจ้งเตือนถี่เกินไปหรือแจ้งเตือนเหตุการณ์ที่ไม่เร่งด่วน จนผู้ดูแลระบบเกิดความเคยชินและละเลยการแจ้งเตือนที่สำคัญจริง
   * **หลักการตั้ง Alert ที่ดี:** แจ้งเตือนเฉพาะเหตุการณ์ที่ **"ต้องมีมนุษย์เข้าไปดำเนินการทันที"** (Actionable Alerts) เช่น อัตราการเกิด `HTTP 500` หรือ `severity="ERROR"` ต่อเนื่อง และตั้งค่าระยะเวลาหน่วงระหว่างการแจ้งเตือน (Notification Rate Limit) ให้เหมาะสม

---

## 7. ความรู้เสริมเชิงแนวคิด (Conceptual / Optional): Distributed Tracing & OpenTelemetry

> **หมายเหตุ:** เนื้อหาในหัวข้อนี้เป็นความรู้เสริมเชิงสถาปัตยกรรมสำหรับระบบขนาดใหญ่ (Microservices) ไม่ได้บังคับให้เขียนโค้ดในปฏิบัติการสัปดาห์ที่ 13

ในระบบองค์กรขนาดใหญ่ คำขอ 1 ครั้งจากผู้ใช้อาจต้องวิ่งผ่านบริการย่อยหลายตัวต่อกัน เช่น `API Gateway -> Order Service -> Payment Service -> Database` หากระบบตอบสนองช้า 8 วินาที การดู Log แยกทีละเครื่องจะหาต้นตอได้ยาก

* **แนวคิด Distributed Tracing:** ระบบจะสร้างรหัสอ้างอิงกลางที่เรียกว่า **`trace_id`** แนบไปกับคำขอตั้งแต่ต้นทางจนถึงปลายทาง และบันทึกช่วงเวลาที่ใช้ในแต่ละบริการย่อย (เรียกว่า **Span**)
* **อุปมาเปรียบเทียบ:** `trace_id` เปรียบเสมือน **"หมายเลขติดตามพัสดุ (Tracking Number)"** ที่ติดอยู่บนกล่องพัสดุตั้งแต่ร้านค้า ศูนย์คัดแยก รถขนส่ง จนถึงมือผู้รับ ทำให้ผู้ดูแลระบบตรวจสอบได้ทันทีว่าคำขอไปติดช้าอยู่ที่บริการใด
* **มาตรฐานสากล:** ปัจจุบันนิยมใช้มาตรฐาน **OpenTelemetry (OTel)** และส่วนหัว HTTP แบบ **W3C Trace Context (`traceparent`)** เพื่อส่งต่อ `trace_id` ข้ามบริการที่พัฒนาด้วยภาษาโปรแกรมต่างกัน (เช่น Python สื่อสารกับ Go)

---

## 8. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เหตุใดระบบที่รันบน Container (เช่น Google Cloud Run) จึงต้องส่ง Log ออกทาง `stdout` / `stderr` แทนการเขียนบันทึกลงไฟล์ภายในเครื่องคอนเทนเนอร์?
2. การตั้งค่า Log Level เป็น `DEBUG` ในสภาพแวดล้อม Production ก่อให้เกิดผลกระทบเชิงลบด้านใดบ้างต่อประสิทธิภาพระบบและค่าใช้จ่ายบนคลาวด์?
3. อธิบายความหมายของภาวะ Alert Fatigue และยกตัวอย่างเกณฑ์การตั้ง Alerting Policy ที่ดีมาอย่างน้อย 2 ประการ
4. (ความรู้เสริมเชิงแนวคิด) ในระบบที่มีบริการย่อยหลายตัว การแนบ `trace_id` ลงใน Structured Log ช่วยให้วิศวกรตรวจสอบสาเหตุของปัญหาได้เร็วขึ้นอย่างไร?
