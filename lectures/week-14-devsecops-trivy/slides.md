---
marp: true
theme: default
paginate: true
header: "03659331-66: DevSecOps: Security in Pipeline"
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
# 03659331-66: DevSecOps: Security in Pipeline
### การรักษาความปลอดภัยใน CI/CD การตรวจจับรหัสผ่าน และสแกนช่องโหว่
**สัปดาห์ที่ 14**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. จาก DevOps สู่ **DevSecOps** และแนวคิด **Shift-Left Security**
2. พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมาร้านอาหาร 4 เสาหลักความปลอดภัย, CVE/CVSS และ Git History
3. การตรวจจับความลับรั่วไหลด้วย **Gitleaks**
4. การสแกนหาช่องโหว่ของ Container Image ด้วย **Trivy** และวิธีอ่านตารางผลลัพธ์
5. การตั้งค่า Security Gate ใน GitHub Actions Pipeline
---

## แนวคิด Shift-Left Security
```text
อดีต:     [Plan] ──> [Code] ──> [Build] ──> [Test] ──> [Deploy] ──> [SECURITY AUDIT] ──> [Production]
                                                                     (พบช่องโหว่ = รื้อแก้ใหม่หมด)

ปัจจุบัน: [Plan] ──> [Code] ──> [Build] ──> [Test] ──> [Deploy] ──> [Production]
           ▲           ▲           ▲           ▲
           └───────────┴─ SECURITY ┴───────────┘
               (ตรวจสอบความปลอดภัยในทุกขั้นตอนแบบอัตโนมัติ)
```
* **อุปมาเปรียบเทียบ:** เหมือนการสร้างบ้าน — การตรวจแบบแปลนและสายไฟตั้งแต่เริ่มสร้าง ย่อมถูกและง่ายกว่าการมารื้อผนังแก้หลังสร้างเสร็จ
---

## พื้นฐานที่ควรรู้: 4 เสาหลักความปลอดภัย (อุปมาร้านอาหาร)
1. **Secret Scanning (Gitleaks):**
   - ตรวจว่าไม่ได้เผลอ **"แปะรหัสตู้เซฟไว้หน้าร้าน"** (API Keys, รหัสผ่าน, Private Keys)
   - ประวัติ Git เหมือน **"กล้องวงจรปิด"** แม้ลบใน Commit ใหม่ก็ยังย้อนดูได้ ต้องเปลี่ยนรหัสผ่าน (Revoke/Rotate) ทันที
2. **SAST (Bandit / Semgrep):**
   - ตรวจ **"สูตรและวิธีปรุงอาหารที่เราเขียนเอง"** หาช่องโหว่ใน Source Code
3. **SCA (Dependabot / Trivy Library Scan):**
   - ตรวจ **"วัตถุดิบสำเร็จรูป (Libraries)"** ใน `requirements.txt` / `package.json` ว่ามีช่องโหว่หรือไม่
4. **Container Image Scanning (Trivy OS Scan):**
   - ตรวจ **"ห้องครัวและอุปกรณ์ทั้งหมด"** (Base Image และ OS Packages)
---

## เข้าใจ CVE, CVSS และวิธีอ่านตารางผลลัพธ์ Trivy
* **CVE (เช่น `CVE-2024-xxxx`):** เปรียบเสมือน **"รหัสชื่อโรคสากล"** ของช่องโหว่แต่ละรายการ
* **CVSS (0 - 10 คะแนน):** เปรียบเสมือน **"ระดับความรุนแรงของอาการ"** (Low, Medium, High, Critical)
* **คอลัมน์สำคัญในรายงาน Trivy:**
  - `Library / Package`: ชื่อแพ็กเกจหรือไลบรารีที่พบปัญหา
  - `Severity`: ระดับความรุนแรง (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`)
  - `Installed Version`: เวอร์ชันที่ติดตั้งอยู่ในโปรเจกต์ปัจจุบัน
  - `Fixed Version`: เวอร์ชันใหม่ที่มีการอุดช่องโหว่แล้ว (เป้าหมายที่เราต้องอัปเกรดไปใช้)
---

## การสร้าง Security Gate ด้วย Trivy บน GitHub Actions
```yaml
- name: Run Trivy Scanner
  uses: aquasecurity/trivy-action@master
  with:
    image-ref: 'my-app:latest'
    format: 'table'
    exit-code: '1' # เริ่มทดสอบด้วย '0' เพื่อดูรายงานก่อน แล้วค่อยปรับเป็น '1' เพื่อบล็อก Pipeline
    ignore-unfixed: true
    vuln-type: 'os,library'
    severity: 'CRITICAL,HIGH'
```
* **ผลลัพธ์:** หากนักพัฒนาเผลอใช้ Base Image หรือ Library เวอร์ชันเก่าที่มีช่องโหว่ร้ายแรง โค้ดจะไม่สามารถถูก Merge หรือ Deploy ขึ้นคลาวด์ได้จนกว่าจะอัปเกรดแก้ไข
