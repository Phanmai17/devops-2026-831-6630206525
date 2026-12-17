# Lab 14: DevSecOps & Security Scanning in CI/CD Pipeline (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจแนวคิด **Shift-Left Security** เพื่อตรวจจับช่องโหว่ความปลอดภัยตั้งแต่ช่วงพัฒนาโค้ดบนเครื่อง Windows
2. ติดตั้งและใช้งานเครื่องมือตรวจจับรหัสผ่านหรือ Secrets รั่วไหล (**Gitleaks**)
3. ติดตั้งและใช้งาน **Trivy** บนเครื่อง Windows และบน GitHub Actions Pipeline พร้อมอ่านตารางรายงานช่องโหว่ได้อย่างถูกต้อง
4. สามารถสร้าง Security Gate และดำเนินการอัปเกรดแก้ไขช่องโหว่ระดับร้ายแรงก่อนปล่อยซอฟต์แวร์สู่ Production

---

## พื้นฐานที่ควรรู้ก่อนเริ่มปฏิบัติการ
* **เหตุใด Container Image ที่มีโค้ดเพียงไม่กี่บรรทัดจึงอาจพบช่องโหว่:** เพราะ Docker Image ประกอบด้วย 2 ชั้นหลัก คือ ชั้นระบบปฏิบัติการพื้นฐาน (OS Packages เช่น Debian/Alpine จากบรรทัด `FROM`) และชั้นไลบรารีของภาษาโปรแกรม (Libraries จาก `requirements.txt`) เครื่องมือ Trivy จะตรวจสอบทั้งสองชั้นเทียบกับฐานข้อมูล **CVE** (รหัสอ้างอิงช่องโหว่สากล) และจัดระดับความรุนแรงตามคะแนน **CVSS**
* **เหตุใด Gitleaks จึงต้องใช้ `fetch-depth: 0`:** ประวัติ Git เปรียบเสมือนกล้องวงจรปิด หากเราเผลอ Commit รหัสผ่านลงไปในอดีตแล้วมาลบทิ้งในภายหลัง รหัสผ่านนั้นยังคงอยู่ในประวัติ Git การตั้งค่า `fetch-depth: 0` ช่วยให้ Gitleaks ตรวจสอบย้อนหลังได้ครบทุก Commit

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: ทำงานต่อใน Repository เดิมจาก Lab 06/07/09 (`devops-my-app`)**
* **คำชี้แจง:** แล็บนี้คือการยกระดับ CI/CD Pipeline สู่ DevSecOps นิสิตจะใช้ Repository `devops-my-app` เดิมที่ตั้งค่าไว้ แล้วเพิ่มไฟล์ Workflow `.github/workflows/security.yml` เพื่อผสานมาตรการความปลอดภัยด้วย Gitleaks และ Trivy เข้าสู่ท่อการส่งมอบซอฟต์แวร์โดยอัตโนมัติ

---

## ขั้นตอนการปฏิบัติการ

### 1. ติดตั้งและทดสอบเครื่องมือความปลอดภัยบน Windows Local

#### ขั้นตอนที่ 1.1: ตรวจสอบความลับรั่วไหลด้วย Gitleaks บน Windows
ติดตั้ง Gitleaks บน Windows ผ่าน `winget` ใน PowerShell:
```powershell
winget install Gitleaks.Gitleaks
```
*(หากติดตั้งแล้วเรียกคำสั่งไม่พบ ให้ปิดและเปิดหน้าต่าง PowerShell ใหม่ 1 ครั้งเพื่อให้ระบบโหลด PATH ล่าสุด)*

ทดสอบสแกนโค้ดในโปรเจกต์ปัจจุบัน:
```powershell
gitleaks detect --source . --verbose
```
* หากไม่มี Secret หลุดในโค้ดและประวัติ Git ระบบจะแสดงข้อความ `no leaks found`

#### ขั้นตอนที่ 1.2: ติดตั้งและสแกน Container Image ด้วย Trivy บน Windows
ติดตั้ง Trivy โดยตรงบน Windows ผ่าน `winget` (ไม่ต้องตั้งค่า Docker Socket Mount):
```powershell
winget install AquaSecurity.Trivy
```
*(ปิดและเปิด PowerShell ใหม่ 1 ครั้งหลังติดตั้งเสร็จ)*

จากนั้นทำการ Build Docker Image และสั่งให้ Trivy สแกนตรวจสอบ:
```powershell
# 1. Build image ในเครื่อง Windows
docker build -t my-app-scan:latest .

# 2. รัน Trivy ตรวจสอบช่องโหว่ทั้งระดับ OS และ Library
trivy image my-app-scan:latest
```

---

### 2. คู่มือการอ่านตารางผลลัพธ์ของ Trivy
เมื่อ Trivy สแกนเสร็จสิ้น จะแสดงผลเป็นตารางดังตัวอย่างด้านล่าง:

```text
+-----------+------------------+----------+-------------------+---------------+
|  LIBRARY  |  VULNERABILITY   | SEVERITY | INSTALLED VERSION | FIXED VERSION |
+-----------+------------------+----------+-------------------+---------------+
| urllib3   | CVE-2023-45803   | MEDIUM   | 1.26.15           | 1.26.18       |
| openssl   | CVE-2024-xxxx    | HIGH     | 3.0.11-1~deb12u2  | 3.0.13-1~deb12|
+-----------+------------------+----------+-------------------+---------------+
```

วิธีอ่านและวิเคราะห์เพื่อแก้ไข:
1. **`LIBRARY`:** ชื่อแพ็กเกจที่มีปัญหา (หากหัวตารางระบุว่าเป็น `debian` หรือ `alpine` แสดงว่าเป็น OS Package จาก Base Image แต่หากระบุว่าเป็น `python-pkg` แสดงว่าเป็น Library จาก `requirements.txt`)
2. **`VULNERABILITY`:** รหัสอ้างอิงช่องโหว่สากล (CVE) ที่สามารถนำไปค้นหารายละเอียดเพิ่มเติมได้
3. **`SEVERITY`:** ระดับความรุนแรงตามคะแนน CVSS (`CRITICAL` ร้ายแรงที่สุด, `HIGH`, `MEDIUM`, `LOW`)
4. **`INSTALLED VERSION`:** เวอร์ชันที่ติดตั้งอยู่ใน Image ของเรา ณ ปัจจุบัน
5. **`FIXED VERSION`:** เวอร์ชันใหม่ที่มีการอุดช่องโหว่แล้ว ซึ่งเป็นเวอร์ชันเป้าหมายที่เราต้องอัปเดตไปใช้งาน (หากช่องนี้ว่างเปล่า แปลว่าผู้พัฒนายังไม่มีแพตช์แก้ไข)

---

### 3. ผนวก Security Scanning เข้าสู่ GitHub Actions Pipeline (เริ่มจากโหมดรายงานผลก่อนสร้าง Gate)

สร้างไฟล์ `.github/workflows/security.yml` ใน VS Code โดยในรอบแรกให้กำหนด `exit-code: '0'` เพื่อดูรายงานผลลัพธ์ก่อนโดยยังไม่บล็อก Pipeline:

```yaml
name: DevSecOps Automated Security Scan

on:
  push:
    branches: [ "main" ]
  pull_request:
    branches: [ "main" ]

jobs:
  secret-scan:
    name: 1. Secret Leak Detection (Gitleaks)
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0 # ดึงประวัติ git ทั้งหมดเพื่อสแกนย้อนหลัง

      - name: Run Gitleaks
        uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

  vulnerability-scan:
    name: 2. Container Vulnerability Scan (Trivy)
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Code
        uses: actions/checkout@v4

      - name: Build Local Image for Security Audit
        run: |
          docker build -t app-to-scan:latest .

      - name: Run Trivy Vulnerability Scanner
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: 'app-to-scan:latest'
          format: 'table'
          exit-code: '0' # รอบแรกตั้งเป็น '0' เพื่ออ่านรายงานช่องโหว่ก่อน จากนั้นจึงเปลี่ยนเป็น '1' เพื่อเปิดใช้งาน Security Gate
          ignore-unfixed: true
          vuln-type: 'os,library'
          severity: 'CRITICAL,HIGH'
```

---

### 4. Push ขึ้น GitHub, เปิดใช้งาน Security Gate และทดสอบแก้ไขช่องโหว่

1. **รอบที่ 1 (โหมดรายงานผล `exit-code: '0'`):**
   ```powershell
   git add .github/workflows/security.yml
   git commit -m "ci: add devsecops gitleaks and trivy scanning in report mode"
   git push origin main
   ```
   * เปิดแท็บ **Actions** บน GitHub แล้วตรวจสอบตารางรายงานจาก Trivy ว่ามีช่องโหว่ระดับ `CRITICAL` หรือ `HIGH` ที่อยู่ในสถานะมี `Fixed Version` หรือไม่

2. **รอบที่ 2 (เปิดใช้งาน Security Gate ด้วย `exit-code: '1'`):**
   * แก้ไขไฟล์ `.github/workflows/security.yml` เปลี่ยน `exit-code: '0'` เป็น `exit-code: '1'` เพื่อให้ Pipeline บล็อกการส่งมอบทันทีหากพบช่องโหว่ร้ายแรง จากนั้น Commit และ Push ขึ้น GitHub
   * **หาก Pipeline แสดงผลล้มเหลว (สีแดง) เนื่องจากพบช่องโหว่:**
     1. ตรวจสอบจากรายงาน Trivy ว่าช่องโหว่มาจาก OS Package หรือ Python Library
     2. **กรณีมาจาก OS Package:** อัปเกรด Base Image ใน `Dockerfile` เป็นเวอร์ชันล่าสุด เช่น `python:3.11-slim` หรือ `python:3.12-slim` (หรือเพิ่มคำสั่งอัปเดตแพ็กเกจความปลอดภัยใน Dockerfile)
     3. **กรณีมาจาก Python Library:** อัปเดตเวอร์ชันใน `requirements.txt` ให้ตรงกับหรือสูงกว่าค่า `Fixed Version` ที่ Trivy แนะนำ
   * Commit และ Push การแก้ไขขึ้นไปใหม่ จนกระทั่ง Pipeline ทั้งหมดผ่านเป็นสีเขียว (Green Build)

---

## งานที่ต้องส่ง (Submission)
1. ส่งภาพหน้าจอรายงานผลลัพธ์ของ Trivy Scan จากหน้า GitHub Actions Console (แสดงผลที่ผ่านการตั้งค่า `exit-code: '1'` แล้ว)
2. เขียนสรุปสั้นๆ (2-3 บรรทัด) ในแบบฟอร์มส่งงานว่า ในโปรเจกต์ของนิสิตพบกี่ช่องโหว่ (CVEs) ระดับใดบ้าง และได้ดำเนินการอัปเกรดแก้ไขอย่างไรจนผ่าน
