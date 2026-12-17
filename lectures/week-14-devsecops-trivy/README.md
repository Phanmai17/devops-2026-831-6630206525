# Week 14: DevSecOps: Shift-Left Security & Automated Scanning

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจปรัชญา Shift-Left Security:** การย้ายการตรวจสอบความปลอดภัยมาไว้ตั้งแต่ช่วงต้นของกระบวนการพัฒนา (Coding & CI)
2. **จำแนกประเภทของการทดสอบความปลอดภัยใน CI/CD Pipeline:** Secret Scanning, SAST, SCA, และ Container Image Scanning
3. **เข้าใจความแตกต่างระหว่าง CVE และเกณฑ์วัดระดับความรุนแรงของช่องโหว่ (CVSS Base Score):** Critical, High, Medium, และ Low
4. **ใช้เครื่องมือสแกนช่องโหว่ระดับสากล:** **Gitleaks** (ตรวจจับ Secrets) และ **Trivy** (ตรวจจับช่องโหว่ใน Container Image, OS Packages และ Libraries)
5. **สร้าง Security Gate บน GitHub Actions:** การสั่งให้ Pipeline แจ้งเตือนหรือหยุดการทำงานอัตโนมัติเมื่อตรวจพบช่องโหว่ร้ายแรง

---

## 2. พื้นฐานที่ควรรู้ก่อนเริ่ม (Foundations & Analogies)

สำหรับผู้เริ่มต้น การทำความเข้าใจคำศัพท์ด้านความมั่นคงปลอดภัยสามารถเทียบเคียงกับสถานการณ์ในชีวิตประจำวันได้ดังนี้:

1. **Shift-Left Security (การตรวจความปลอดภัยตั้งแต่ต้นทาง):**
   * **อุปมาเปรียบเทียบ:** เปรียบเสมือน **"การสร้างบ้าน"** การตรวจสอบแบบแปลนและสายไฟตั้งแต่ช่วงเริ่มก่อสร้าง (Shift-Left) ย่อมแก้ไขได้ง่ายและประหยัดค่าใช้จ่ายกว่าการมารื้อผนังแก้สายไฟหลังจากสร้างเสร็จและทาสีเรียบร้อยแล้ว
2. **4 เสาหลักของการตรวจสอบความปลอดภัยอัตโนมัติ (เปรียบเทียบกับการเปิดร้านอาหาร):**
   * **Secret Scanning:** เหมือนการตรวจสอบว่าพนักงานไม่ได้เผลอ **"แปะรหัสตู้เซฟหรือรหัสผ่านร้านไว้ที่หน้าร้าน"** (การเผลอ Commit API Key หรือรหัสผ่านลง Git)
   * **SAST (Static Application Security Testing):** เหมือนการตรวจสอบ **"สูตรอาหารและวิธีปรุงที่เราทำเอง"** ว่าสะอาดปลอดภัยหรือไม่ (การสแกนซอร์สโค้ดที่เราเขียนเอง เช่น หาช่องโหว่ SQL Injection)
   * **SCA (Software Composition Analysis):** เหมือนการตรวจสอบ **"วัตถุดิบสำเร็จรูป (ซอส/เครื่องปรุง) ที่ซื้อมาจากผู้ผลิตรายอื่น"** ว่าหมดอายุหรือถูกเรียกคืนหรือไม่ (การสแกน Library ภายนอกใน `requirements.txt` หรือ `package.json`)
   * **Container Image Scanning:** เหมือนการตรวจสอบ **"ห้องครัวและอุปกรณ์ทั้งหมด"** ว่ามีจุดชำรุดหรืออันตรายหรือไม่ (การสแกน Base Image และ OS Packages ภายใน Docker Container เช่น Debian หรือ Alpine)
3. **CVE และ CVSS คืออะไร:**
   * **CVE (Common Vulnerabilities and Exposures):** เปรียบเสมือน **"รหัสชื่อโรคหรือรหัสคดีสากล"** ที่ใช้อ้างอิงช่องโหว่แต่ละรายการทั่วโลก เช่น `CVE-2024-12345`
   * **CVSS (Common Vulnerability Scoring System):** เปรียบเสมือน **"ระดับความรุนแรงของอาการตั้งแต่ 0 ถึง 10 คะแนน"** แบ่งเป็น Low, Medium, High, และ Critical (9.0 - 10.0)
4. **เหตุใดการลบรหัสผ่านใน Commit ใหม่จึงไม่เพียงพอ (Git History Immutability):**
   * **อุปมาเปรียบเทียบ:** ประวัติการ Commit ใน Git เปรียบเสมือน **"บันทึกกล้องวงจรปิด"** ต่อให้เราลบบรรทัดรหัสผ่านออกแล้ว Commit ใหม่ ผู้ไม่หวังดีที่ย้อนดูประวัติ Commit เก่าก็ยังสามารถเห็นรหัสผ่านเดิมได้ ดังนั้นหากรหัสผ่านรั่วไหลเข้า Git แล้วต้องทำการ **ยกเลิกและสร้างรหัสผ่านใหม่ (Revoke/Rotate)** ทันที

---

## 3. The Shift-Left Security Philosophy

ในอดีต ความปลอดภัย (Security) มักเป็นขั้นตอนสุดท้ายก่อนปล่อยระบบ ซึ่งทำให้ค่าใช้จ่ายในการแก้ไขสูงมาก:

```text
  Traditional Security:
  [ Plan -> Code -> Build -> Test -> Deploy ] ──>  [ Security Audit (สัปดาห์สุดท้าย) ]
  - ปัญหา: พบช่องโหว่ใหญ่ตอนใกล้เปิดตัว ต้องรื้อแก้โค้ดใหม่ทั้งหมด หรือปล่อยระบบทั้งที่มีช่องโหว่

  DevSecOps (Shift-Left):
  [ Plan ->  Code ->  Build ->  Test ->  Deploy ->  Monitor ]
             │           │           │
       Secret Scan    SAST/SCA    Container Scan (Trivy)
  - ตรวจสอบความปลอดภัยตั้งแต่ก้าวแรก พบเร็ว แก้ง่าย ปลอดภัยตลอดวงจรชีวิต
```

---

## 4. The 4 Pillars of Automated Security Testing

```text
  1. Secret Scanning (Gitleaks, Trufflehog):
     - ค้นหา API Keys, รหัสผ่าน, Private Keys ที่อาจเผลอ Commit เข้า Git

  2. Static Application Security Testing (SAST - Bandit, Semgrep):
     - สแกนหาช่องโหว่ใน Source Code ที่เราเขียนเอง (เช่น SQL Injection, Hardcoded Passwords)

  3. Software Composition Analysis (SCA - Dependabot, pip-audit, Trivy):
     - สแกน Open-source Dependencies และ Libraries ใน requirements.txt เทียบกับฐานข้อมูล CVE

  4. Container Image Scanning (Aqua Trivy, Grype):
     - สแกน Base Image และ OS Packages (Debian/Alpine) ใน Container ว่ามีช่องโหว่หรือไม่
```

---

## 5. ตัวอย่างการเพิ่ม Security Gate ใน GitHub Actions (`security.yml`)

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
          fetch-depth: 0 # ดึง History ทั้งหมดเพื่อตรวจย้อนหลัง (เปรียบเสมือนตรวจกล้องวงจรปิดย้อนหลัง)

      # ---------------------------------------------------------
      # ด่านที่ 1: ตรวจจับ Secrets ตกค้างด้วย Gitleaks
      # ---------------------------------------------------------
      - name: 2. Run Gitleaks (Secret Detection)
        uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

      # ---------------------------------------------------------
      # ด่านที่ 2: Build และสแกน Container Image + Libraries ด้วย Trivy
      # ---------------------------------------------------------
      - name: 3. Build Local Image
        run: docker build -t local/sample-app:scan sample-app/

      - name: 4. Run Trivy Vulnerability Scanner
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'local/sample-app:scan'
          format: 'table'
          exit-code: '1' # บังคับ Pipeline ล้มเหลวทันทีหากพบช่องโหว่ระดับที่กำหนด
          ignore-unfixed: true
          vuln-type: 'os,library'
          severity: 'CRITICAL,HIGH'
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เหตุใดการใช้ Base Image ชนิด `python:3.11-slim` หรือ `python:3.11-alpine` จึงมีจำนวนช่องโหว่ความปลอดภัยน้อยกว่า `python:3.11` (Full Image)?
2. หาก Gitleaks ตรวจพบรหัสผ่านใน Git History ย้อนหลังเมื่อ 3 วันที่แล้ว แม้ว่าในโค้ดปัจจุบันจะลบออกไปแล้ว เหตุใดเราจึงต้องทำการ Revoke/Rotate รหัสผ่านนั้นใหม่ทันที?
3. อธิบายความแตกต่างระหว่าง CVE (Common Vulnerabilities and Exposures) และ CVSS (Common Vulnerability Scoring System)
4. อธิบายความแตกต่างระหว่างการสแกนแบบ SAST, SCA และ Container Image Scanning โดยยกตัวอย่างสิ่งที่แต่ละเครื่องมือตรวจสอบ
