---
marp: true
theme: default
paginate: true
header: "03659331-66: Container CI Pipeline & GHCR"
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
# 03659331-66: Container CI Pipeline & GHCR
### การจัดเก็บ Container Artifacts และการทำ Automated Build & Push
**สัปดาห์ที่ 07**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. พื้นฐานที่ควรรู้ก่อนเริ่ม: อุปมาสมุดสูตร vs โกดัง และ `:latest` Anti-pattern
2. บทบาทของ Artifact Registry และ Docker Hub vs GHCR
3. การตั้งค่าสิทธิ์และการพิสูจน์ตัวตน: `GITHUB_TOKEN` vs PAT
4. Semantic Versioning (SemVer) กับการติดแท็ก Container
5. Multi-Platform Build (QEMU) และ GitHub Actions Cache (Conceptual / Optional)
---

## อุปมา: สมุดสูตรอาหาร vs โกดังอาหารสำเร็จรูป
* **Git Repository (สมุดสูตรอาหารและวัตถุดิบ):** เก็บซอร์สโค้ดที่นักพัฒนาแก้ไขร่วมกัน
* **Container Registry / GHCR (โกดังอาหารแช่แข็งพร้อมอุ่น):** เก็บ Docker Image ที่ผ่านการ Build และ Test แล้ว พร้อมให้เซิร์ฟเวอร์ดึงไปรันได้ทันที
* **ทำไม `:latest` จึงเป็น Anti-pattern?**
  - เปรียบเสมือน **การสั่งยาโดยไม่ระบุเลขรุ่น (Lot)**
  - วันนี้รันได้ พรุ่งนี้อาจเปลี่ยนเป็นเวอร์ชันอื่น ทำให้ตรวจสอบย้อนกลับและ Rollback ไม่ได้
---

## วงจรของ Artifact ใน DevOps Pipeline
```text
Source Code (Git)
  │
  ▼
[CI Pipeline] ──> Run Tests ──> PASS!
  │
  ▼
Build Docker Image
  │
  ▼
Tagging (v1.2.0, sha-abcdef)
  │
  ▼
Push to Container Registry (GHCR / Google Artifact Registry)
  │
  ▼
[Ready for Deployment to Cloud]
```
---

## ทำความรู้จัก Semantic Versioning (SemVer)
รูปแบบ: `v<MAJOR>.<MINOR>.<PATCH>`
* **MAJOR (1.0.0 -> 2.0.0):** มีการเปลี่ยนแปลงครั้งใหญ่ มี Breaking Changes ที่เข้ากันไม่ได้กับของเดิม
* **MINOR (1.1.0 -> 1.2.0):** มีการเพิ่มฟีเจอร์ใหม่ แต่ยังเข้ากันได้กับของเดิม (Backward Compatible)
* **PATCH (1.0.1 -> 1.0.2):** การแก้บั๊กเล็กน้อย ปรับปรุงความปลอดภัย

> ใน CI/CD เราจะติดแท็ก Image ทั้งแบบ **Commit SHA** (เพื่อย้อนรอยได้ 100%) และแบบ **SemVer** (สำหรับ Release)
---

## การใช้ GitHub Container Registry (GHCR) และเปรียบเทียบ Token
ข้อดีของ GHCR:
- ผูกกับ GitHub Repository ทันที และไม่จำกัด Rate Limit เหมือน Docker Hub Free Tier
- URL ของ Image: `ghcr.io/<github-username>/<repo-name>:<tag>` (ตัวพิมพ์เล็กทั้งหมด)

| `GITHUB_TOKEN` (สำหรับ GitHub Actions) | PAT Classic (สำหรับเครื่องนิสิต) |
| :--- | :--- |
| บัตรผ่านชั่วคราวที่ GitHub สร้างให้อัตโนมัติ | กุญแจส่วนตัวที่นิสิตต้องสร้างเอง |
| หมดอายุทันทีเมื่อ Workflow ทำงานเสร็จ | ใช้สำหรับ `docker login ghcr.io` บน Windows |
| กำหนดสิทธิ์ในไฟล์ YAML (`packages: write`) | ต้องเลือก Scope `read:packages` |
---

## Multi-Platform Build และ Build Cache (Conceptual / Optional)
* **ปัญหาต่างสถาปัตยกรรม CPU:** เครื่อง Apple Silicon (`linux/arm64`) สร้าง Image ที่อาจรันบน Cloud Server (`linux/amd64`) ไม่ได้ (`exec format error`)
* **แนวทางแก้ไข (ระดับแนวคิด):** ใช้ `docker/setup-qemu-action` ร่วมกับ `docker/setup-buildx-action` เพื่อ Build รองรับหลายแพลตฟอร์มพร้อมกัน
* **Build Cache (`type=gha`):** เก็บ Layer ของ Docker Image ไว้บน GitHub Actions Cache เพื่อลดเวลา Build ในรอบถัดไป