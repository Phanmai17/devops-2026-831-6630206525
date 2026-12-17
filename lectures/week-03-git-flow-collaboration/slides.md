---
marp: true
theme: default
paginate: true
header: "03659331-66: Git Collaboration & Branching"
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
# 03659331-66: Git Collaboration & Branching
### กลยุทธ์การแตกกิ่ง การทำงานร่วมกันเป็นทีม และ Pull Request
**สัปดาห์ที่ 03**

ผู้สอน: **อ.บุญชู จิตนุพงศ์**
ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์

---

## Agenda วันนี้
1. ความสำคัญของ Branching Strategy
2. เปรียบเทียบ: GitFlow vs Trunk-based Development
3. Pull Request (PR) Workflow & Code Review
4. Conventional Commits Standard
5. การจัดการและแก้ไข Merge Conflicts
---

## ทำไมต้องแตก Branch? (อุปมา: ต้นฉบับรายงานกับสำเนาร่าง)
* **อุปมาเปรียบเทียบ:**
  - `main` = **เอกสารต้นฉบับที่สมบูรณ์พร้อมส่ง** (ห้ามแก้ตรงๆ โดยไม่ตรวจ)
  - `feature branch` = **สำเนาร่างที่แต่ละคนแยกไปทำบทของตนเอง**
  - `Pull Request (PR)` = **ใบขออนุมัติให้เพื่อนช่วยตรวจทานก่อนรวมเข้าต้นฉบับ**
* **วัตถุประสงค์ของการใช้ Branch:**
  - แยกสภาพแวดล้อมการพัฒนาฟีเจอร์ให้อิสระ (Isolation)
  - เปิดโอกาสให้มีการตรวจสอบคุณภาพโค้ด (Code Review) ก่อนรวมเข้าส่วนกลาง
---

## GitFlow vs Trunk-Based Development
* **GitFlow (ดั้งเดิม):**
  - มีหลาย branch ถาวร: `main`, `develop`, `release/*`, `hotfix/*`
  - กิ่งมีอายุยืนยาว (Long-lived branches)
  - มักเกิด **"Merge Hell"** เมื่อต้องเอากิ่งมารวมกัน
* **Trunk-Based Development (DevOps ยุคใหม่):**
  - ยึด Branch `main` (Trunk) เป็นหลัก
  - แตกกิ่งฟีเจอร์สั้นๆ (Short-lived feature branch: 1-2 วัน)
  - Merge กลับเข้า `main` บ่อยๆ เพื่อให้ CI ทำงานได้มีประสิทธิภาพสูงสุด
---

## มาตรฐาน Conventional Commits
ช่วยให้อ่านประวัติโค้ดง่าย และทำ Auto-generate Changelog / SemVer ได้:
```text
<type>(<scope>): <subject>

ตัวอย่าง:
feat(home): add contact form on landing page
fix(login): check empty password before submit
docs(readme): update installation steps
chore(deps): update python package version
test(user): add unit test for duplicate email
```
---

## วงจร Pull Request (PR) & Code Review
1. แตก branch: `git checkout -b feature/user-profile`
2. Commit โค้ดและ Push: `git push -u origin feature/user-profile`
3. เปิด **Pull Request (PR)** บน GitHub พร้อมเขียนคำอธิบาย
4. **Peer Review:** เพื่อนในทีมตรวจสอบความสะอาด, Logic, และความปลอดภัย
5. เมื่อ CI ผ่าน และ Reviewer กด **Approve** จึงทำการ **Merge**
---

## การรับมือกับ Merge Conflicts
* เกิดขึ้นเมื่อมี 2 คนแก้ไขไฟล์เดียวกันที่บรรทัดเดียวกัน
* **วิธีแก้ปัญหาอย่างปลอดภัย:**
  ```bash
  # 1. สลับไปดึง main ล่าสุด
  git checkout main && git pull origin main
  # 2. กลับมา branch ตัวเอง แล้วดึง main มาผสาน
  git checkout feature/my-feature
  git merge main
  # 3. เปิด VS Code เพื่อเลือกโค้ดที่ถูกต้อง บันทึกไฟล์
  git add .
  git commit -m "fix: resolve merge conflict with main"
  git push origin feature/my-feature
  ```