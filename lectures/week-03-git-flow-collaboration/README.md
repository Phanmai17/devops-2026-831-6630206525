# Week 03: Git Branching Strategies, Git Flow & Team Collaboration

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจกลไกของ Git Branch:** อธิบายได้ว่าแท้จริงแล้ว Branch ใน Git เป็นเพียงตัวชี้ (41-byte pointer) ไม่ใช่การก๊อปปี้ไฟล์
2. **เปรียบเทียบกลยุทธ์การแตกกิ่ง (Branching Strategies):** ระหว่าง Git Flow, GitHub Flow และ Trunk-based Development พร้อมเลือกใช้ให้เหมาะกับบริบท
3. **วิเคราะห์ความแตกต่างระหว่าง Git Merge และ Git Rebase** (Fast-Forward, 3-Way Merge, Linear History)
4. **แก้ไข Merge Conflicts** ได้อย่างเป็นระบบและปลอดภัย
5. **สร้างวัฒนธรรม Code Review ที่มีประสิทธิภาพ** ผ่าน Pull Requests (PRs), Conventional Commits และ Branch Protection Rules

---

## 1.5 พื้นฐานที่ควรรู้ก่อนเริ่ม (10 นาที): อุปมาต้นฉบับรายงานและสำเนาร่างงานกลุ่ม

เพื่อให้เห็นภาพการทำงานร่วมกันผ่าน Git Branch และ Pull Request ได้ชัดเจนโดยไม่ต้องกังวลเรื่องคำศัพท์เทคนิค สามารถเปรียบเทียบกับการทำรายงานกลุ่มได้ดังนี้:
1. **Branch `main` (เอกสารต้นฉบับสมบูรณ์):** เปรียบเหมือนไฟล์รายงานฉบับจริงที่พร้อมส่งอาจารย์ ห้ามใครเข้าไปแก้ไขโดยพลการจนกว่าจะผ่านการตรวจสอบแล้ว
2. **Feature Branch (สำเนาร่างของแต่ละคน):** เปรียบเหมือนการที่สมาชิกแต่ละคนคัดลอกไฟล์แยกไปเขียนบทของตนเอง (เช่น `feature/user-profile`) หากแก้ไขผิดพลาดจะไม่กระทบต้นฉบับหลัก
3. **Pull Request / PR (ใบขออนุมัติตรวจทาน):** เมื่อสมาชิกทำส่วนของตนเสร็จ จะเปิด PR บน GitHub เพื่อส่งให้เพื่อนร่วมทีมช่วยอ่านตรวจทาน (Code Review) ก่อนกดรวมเนื้อหา (Merge) กลับเข้าสู่ต้นฉบับ `main`

*(หมายเหตุ: ในรายวิชานี้ นิสิตจะใช้รูปแบบ **GitHub Flow** คือ แตก Feature Branch จาก `main` -> ทำเสร็จเปิด PR -> ให้เพื่อน Review -> Merge เข้า `main` เป็นแนวทางหลักตลอดภาคการศึกษา)*

---

## 2. [ความรู้เสริม (Optional / Conceptual)] Anatomy of a Git Branch (เบื้องหลังกลไกของ Branch)

> [!NOTE]
> เนื้อหาในหัวข้อนี้เป็น **ความรู้เสริมเชิงแนวคิด (Optional / Conceptual)** เพื่ออธิบายเหตุผลที่ Git แตกกิ่งได้รวดเร็ว นิสิตไม่จำเป็นต้องจำโครงสร้างไฟล์ภายใน `.git/refs/` ในสัปดาห์นี้

ในระบบ VCS ยุคเก่า การแตก Branch คือการก๊อปปี้โฟลเดอร์โปรเจกต์ทั้งหมด (หนักและช้า) 
แต่ใน Git **Branch เป็นเพียงไฟล์ Text ขนาด 41 bytes** ใน `.git/refs/heads/<branch-name>` ที่เก็บค่า Commit SHA-1 40 ตัวอักษรบวกกับ newline 1 ตัว:

```text
               Commit C1 <─── Commit C2 <─── Commit C3  [main]
                                               ▲
                                               │
                                             [HEAD]  (ชี้ว่าเรากำลังยืนอยู่ที่ branch ไหน)

  เมื่อสั่ง: git branch feature-login
  ผลลัพธ์: สร้างไฟล์ .git/refs/heads/feature-login ที่ชี้ไปที่ C3 (ยังไม่มีการก๊อปปี้โค้ดใดๆ)

               Commit C1 <─── Commit C2 <─── Commit C3  [main]
                                               ▲
                                               ├── [feature-login]
                                               └── [HEAD]
```

---

## 3. Branching Strategies Comparison (เปรียบเทียบกลยุทธ์การแตกกิ่ง)

```text
1. Git Flow (แบบดั้งเดิม: เหมาะกับซอฟต์แวร์ที่ปล่อยเป็นรอบเวอร์ชัน เช่น Mobile App / Desktop Software)
   main ───────●───────────────────────────●─────────────────── (Production Releases)
                \                         /
   develop ──────●───●───────●───────────●───────────────────── (Integration)
                      \     /
   feature ────────────●───●                                   (Feature work)

2. Trunk-Based Development (แนวทางของ DevOps / CI/CD ยุคใหม่: เหมาะกับ Web App / Microservices)
   main (Trunk) ───●───────●───────●───────●───────●───────●─── (Always Deployable!)
                    \     / \     / \     /
   short-lived branch●───●   ●───●   ●───●                     (อายุไม่เกิน 1 - 2 วัน)
```

| กลยุทธ์ (Strategy) | วงจรชีวิตของ Branch | ข้อดี | ข้อจำกัด |
| :--- | :--- | :--- | :--- |
| **Git Flow** | ยาวนาน (สัปดาห์/เดือน) มีกิ่ง `develop`, `release`, `hotfix` | ควบคุม Release แน่นหนา | เกิด Merge Hell บ่อย, ไม่เอื้อต่อการทำ Continuous Delivery |
| **GitHub Flow** | สั้น (แตกจาก `main` -> ทำเสร็จเปิด PR -> Merge เข้า `main`) | เรียบง่าย ไม่ซับซ้อน | ต้องมี Automated Tests (CI) ที่เข้มแข็งมาก |
| **Trunk-Based Development** | สั้นมาก (ชั่วโมง/วันเดียว) ทุกคน Merge เข้ากิ่งหลักบ่อยๆ | ป้องกัน Merge Conflicts, ส่งมอบคุณค่าได้เร็วที่สุด | ต้องใช้ Feature Flags ควบคุมการเปิดปิดฟีเจอร์ที่ยังไม่เสร็จ |

---

## 4. Merge vs Rebase (การรวมกิ่งโค้ด)

> [!NOTE]
> ในการเรียนและทำ Lab 03 ให้นิสิตใช้งาน **`git merge`** เป็นหลัก ส่วน **`git rebase`** เป็น **ความรู้เสริมเชิงแนวคิด (Optional / Conceptual)** เพื่อให้รู้จักเมื่อพบเห็นในการทำงานจริง

```text
สถานการณ์เริ่มต้น:
          (feature) C3 ─── C4
                   /
   C1 ─── C2 ─────● 
                  \
            (main) C5

-------------------------------------------------------------------------------------
1. git merge feature (สร้าง Merge Commit ใหม่ เชื่อมโยงประวัติศาสตร์จริง):
          (feature) C3 ─── C4 ──────┐
                   /                ▼
   C1 ─── C2 ─────● ──────── C5 ─── C6 (Merge Commit) [main]

2. git rebase main (ย้ายฐานของ feature ไปต่อท้าย main ให้ประวัติเป็นเส้นตรง):
   C1 ─── C2 ─── C5 ─── C3' ─── C4' (feature)
   • ข้อควรระวัง: [ข้อควรระวัง] ห้าม Rebase กิ่งสาธารณะ (Public/Shared Branch) ที่ผู้อื่นใช้งานร่วมกันเด็ดขาด!
```

---

## 5. การรับมือและแก้ไข Merge Conflicts

Merge Conflict จะเกิดขึ้นเมื่อ **สองกิ่งมีการแก้ไข "ไฟล์เดียวกันในบรรทัดเดียวกัน"**:

```text
<<<<<<< HEAD (โค้ดในกิ่งปัจจุบันของเรา เช่น main)
def get_user_status(user_id):
    return "active_verified"
=======
def get_user_status(user_id):
    return "active"
>>>>>>> feature-auth (โค้ดจากกิ่งที่เรากำลังดึงเข้ามารวม)
```

### ขั้นตอนการแก้ปัญหาอย่างมืออาชีพ:
1. ตรวจสอบไฟล์ที่มีปัญหาด้วย `git status`
2. เปิดไฟล์ใน VS Code แล้วเลือกว่าจะ:
   * *Accept Current Change* (ใช้ของกิ่งปัจจุบัน)
   * *Accept Incoming Change* (ใช้ของกิ่งที่ดึงเข้ามา)
   * *Accept Both Changes* หรือเขียนรวมกันใหม่
3. ลบสัญลักษณ์ `<<<<<<<`, `=======`, `>>>>>>>` ออกให้หมด
4. บันทึกและทดสอบรันโค้ดว่าไม่พัง
5. สั่ง `git add <file>` และ `git commit` เพื่อจบการ Merge

---

## 6. Conventional Commits มาตรฐานการเขียน Commit Message

การเขียนข้อความ Commit ที่เป็นมาตรฐานช่วยให้สร้าง Changelog อัตโนมัติและอ่านประวัติได้ง่าย:

```text
<type>(<scope>): <subject>

[optional body]

[optional footer(s)]
```

### Type ที่นิยมใช้:
* `feat`: เพิ่มฟีเจอร์ใหม่ให้กับผู้ใช้ (เช่น `feat(auth): add google oauth2 login`)
* `fix`: แก้ไขบั๊ก (เช่น `fix(api): resolve null pointer exception in payment flow`)
* `docs`: ปรับปรุงเฉพาะเอกสาร (เช่น `docs: update installation guide in readme`)
* `refactor`: ปรับปรุงโครงสร้างโค้ดโดยไม่เปลี่ยนพฤติกรรมการทำงาน
* `test`: เพิ่มหรือปรับปรุง Unit Tests / Integration Tests
* `chore`: งานจิปาถะ เช่น อัปเดต dependencies หรือ build tools

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดทีมที่ใช้แนวทาง DevOps สมัยใหม่จึงพยายามหลีกเลี่ยงการมี Long-lived Feature Branches (กิ่งที่เปิดค้างไว้นานนับเดือน)?
2. *(คำถามเสริม - Optional)* หากคุณต้องการรวมโค้ดจากกิ่ง `feature` เข้า `main` โดยอยากให้ Git History เรียงต่อกันเป็นเส้นตรงสวยงาม ควรเลือกใช้คำสั่งใด และมีข้อควรระวังอย่างไร?
3. ใน GitHub การตั้งค่า "Branch Protection Rules" ให้กับกิ่ง `main` ช่วยลดความเสี่ยงในการส่งมอบซอฟต์แวร์ได้อย่างไรบ้าง?
