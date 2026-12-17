# Week 02: Version Control System & Git Architecture Internals

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **อธิบายความแตกต่างเชิงสถาปัตยกรรม** ระหว่าง Centralized VCS (เช่น SVN) และ Distributed VCS (Git) ได้
2. **เข้าใจโครงสร้างข้อมูลภายในของ Git (Git Internals)**: Blob, Tree, Commit และ Directed Acyclic Graph (DAG)
3. **วิเคราะห์วงจรชีวิตของไฟล์ใน The Three Trees / States**: Working Directory, Staging Area (Index), และ Git Repository (.git)
4. **ใช้คำสั่ง Git CLI พื้นฐานในระดับลึก** (`status`, `diff`, `log --graph`, `restore`, `reset`, `revert`) ได้อย่างถูกต้องและปลอดภัย
5. **ออกแบบและเขียนไฟล์ `.gitignore`** เพื่อป้องกันการรั่วไหลของไฟล์ Secret, Cache และ Dependency

---

## 1.5 พื้นฐานที่ควรรู้ก่อนเริ่ม (10 นาที): แนวคิดจุดเซฟเกม ตะกร้าสินค้า และไฟล์ซ่อน (Dotfiles)

สำหรับผู้เริ่มต้นใช้งาน Git สามารถทำความเข้าใจพื้นที่ทำงานทั้ง 4 ส่วนได้ด้วยอุปมาต่อไปนี้:
1. **Working Directory (โต๊ะทำงาน):** โฟลเดอร์ในเครื่องที่เรากำลังเปิดไฟล์แก้ไขอยู่ตามปกติ
2. **Staging Area (`git add` - ตะกร้าเลือกชิ้นงาน):** การหยิบเฉพาะไฟล์ที่แก้ไขเสร็จแล้วใส่ลงใน "ตะกร้า/กล่องพัสดุ" เพื่อเตรียมบันทึก (ทำให้เราเลือกส่งเฉพาะบางไฟล์ได้ ไม่จำเป็นต้องส่งทุกไฟล์บนโต๊ะ)
3. **Local Repository (`git commit` - จุดเซฟเกมในเครื่อง):** การปิดกล่อง ติดฉลากอธิบาย (Commit Message) และบันทึกเป็น "จุดเซฟถาวร" ลงในประวัติของเครื่องเรา (โฟลเดอร์ `.git`) ซึ่งสามารถย้อนกลับมาดูได้เสมอ
4. **Remote Repository (`git push` - คลาวด์สำรองบน GitHub):** การอัปโหลดจุดเซฟจากเครื่องของเราขึ้นไปเก็บบน GitHub เพื่อสำรองข้อมูลและแบ่งปันให้เพื่อนร่วมทีม

**ข้อควรรู้เกี่ยวกับไฟล์ซ่อน (Dotfiles) และความลับ (Secrets):**
* ไฟล์หรือโฟลเดอร์ที่ขึ้นต้นด้วยเครื่องหมายจุด (`.`) เช่น `.git`, `.gitignore`, `.env` คือไฟล์ตั้งค่าระบบที่มักถูกซ่อนไว้โดยอัตโนมัติในตัวจัดการไฟล์ของระบบปฏิบัติการ
* ไฟล์ที่เก็บรหัสผ่านหรือคีย์เชื่อมต่อระบบ (เช่น `.env`) ห้ามนำไป Commit ขึ้น GitHub โดยเด็ดขาด เปรียบเหมือน **"การโพสต์รูปบัตรประชาชนหรือรหัสบัตร ATM ลงสื่อสังคมออนไลน์"** แม้จะลบทิ้งในภายหลัง ประวัติเดิมในระบบก็ยังคงสามารถถูกค้นคืนได้

---

## 2. Centralized VCS vs Distributed VCS

```text
  Centralized VCS (SVN, Perforce)                 Distributed VCS (Git, Mercurial)
  
       [ Central Server ]                              [ Remote Server (GitHub) ]
         /      |      \                                  /         |         \
    Checkout Checkout Checkout                         Clone      Clone      Clone
       /        |        \                               /          |          \
   [Dev A]   [Dev B]   [Dev C]                       [Dev A]     [Dev B]     [Dev C]
                                                 (Full Repo) (Full Repo) (Full Repo)
  
  • ปัญหา: Single Point of Failure              • ข้อดี: ทำงาน Offline ได้ 100%, 
  • ทำงาน Offline ไม่ได้ ถ้า Server ล่ม             ทุกเครื่องมี History ครบถ้วน,
    ทุกคนจะ Commit หรือดูประวัติไม่ได้             มีความยืดหยุ่นและปลอดภัยสูงมาก
```

---

## 3. [ความรู้เสริม (Optional / Conceptual)] Git Internals: โครงสร้างข้อมูลภายในของ Git

> [!NOTE]
> เนื้อหาในหัวข้อนี้เป็น **ความรู้เสริมเชิงแนวคิด (Optional / Conceptual)** เพื่อช่วยให้นิสิตเห็นภาพเบื้องหลังการทำงานของ Git ในสัปดาห์นี้ไม่จำเป็นต้องท่องจำโครงสร้าง Hash หรือสิทธิ์ไฟล์แบบ Unix ให้มุ่งเน้นความเข้าใจวงจรการทำงานในหัวข้อที่ 4 เป็นหลัก

หลายคนมองว่า Git เป็นระบบบันทึกความต่าง (Delta-based) แต่แท้จริงแล้ว **Git มองข้อมูลเป็นภาพถ่ายของระบบไฟล์ (Snapshot Stream)** ผ่านโครงสร้างแบบ **Content-Addressable Key-Value Store**:

```text
                  +-----------------------------------------+
                  |               Commit Object             |
                  |  Hash: a1b2c3d...                       |
                  |  Tree: 4f5e6d... (Root directory)       |
                  |  Parent: 0f9e8d... (Previous commit)    |
                  |  Author / Committer & Message           |
                  +-----------------------------------------+
                                       │
                                       ▼
                  +-----------------------------------------+
                  |                Tree Object              |
                  |  100644 blob e69de2...  README.md       |
                  |  040000 tree 8a3f12...  src/            |
                  +-----------------------------------------+
                             /                   \
                            ▼                     ▼
                  [ Blob: README.md ]       [ Tree: src/ ]
                  (Raw file contents)             │
                                                  ▼
                                            [ Blob: main.py ]
```

### ชนิดของ Git Objects ในโฟลเดอร์ `.git/objects/`:
1. **Blob (Binary Large Object):** เก็บเนื้อหาของไฟล์ล้วนๆ (ไม่เก็บชื่อไฟล์หรือ permission) มี Key เป็นค่า SHA-1 / SHA-256 Hash ของเนื้อหา
2. **Tree:** ทำหน้าที่เหมือน Directory เก็บรายการชื่อไฟล์, สิทธิ์ (Permission), และชี้ไปยัง Blob หรือ Sub-tree
3. **Commit:** เก็บ Metadata ของการบันทึกงาน (ผู้เขียน, วันเวลา, ข้อความ) และชี้ไปยัง Root Tree พร้อม Parent Commit
4. **Tag / Annotated Tag:** จุดอ้างอิงถาวรที่ตั้งชื่อไว้ เช่น `v1.0.0`

---

## 4. สถาปัตยกรรม 3 ระดับ: The Three States of Git

ก่อนที่การเปลี่ยนแปลงจะกลายเป็นประวัติศาสตร์ถาวรใน Git ข้อมูลจะเคลื่อนที่ผ่าน 3 โซนหลัก:

```text
+-----------------------+     git add      +-----------------------+    git commit     +-----------------------+
|   Working Directory   | ───────────────> |      Staging Area     | ────────────────> |       Repository      |
|    (Sandbox ที่เราแก้)  |                  |        (Index)        |                   |      (.git database)  |
|                       | <─────────────── |                       |                   |                       |
+-----------------------+   git checkout   +-----------------------+                   +-----------------------+
                                  หรือ git restore
```

| สถานะ (State) | ความหมาย | คำสั่งตรวจสอบ |
| :--- | :--- | :--- |
| **Untracked / Modified** | ไฟล์ถูกแก้ไขใน Working Directory แต่ยังไม่ได้นำเข้าคิว | `git status` หรือ `git diff` |
| **Staged** | ไฟล์ถูกจัดเตรียมไว้ใน Index เตรียมพร้อมสำหรับการ Commit | `git diff --staged` |
| **Committed** | ข้อมูลถูกบันทึกเป็น Snapshot ถาวรลงในฐานข้อมูล `.git` เรียบร้อย | `git log --oneline` |

---

## 5. คำสั่งปฏิบัติการที่สำคัญ & การถอดรหัสการทำงาน

### 5.1 การยกเลิกและแก้ไขข้อผิดพลาด (Undo Operations)
* **ยกเลิกการแก้ไขใน Working Directory (ไฟล์ที่ยังไม่ได้ `git add`):**
  ```bash
  git restore <file_name>
  ```
* **นำไฟล์ออกจาก Staging Area กลับมาที่ Working Directory:**
  ```bash
  git restore --staged <file_name>
  ```
* **แก้ไขข้อความ Commit ล่าสุด หรือเติมไฟล์ที่ลืม Add:**
  ```bash
  git commit --amend -m "chore: correct commit message"
  ```
* **[ความรู้เสริม (Optional / Conceptual)] ความแตกต่างระหว่าง `reset` และ `revert`:**
  *(หมายเหตุ: `HEAD` คือตัวชี้ที่ระบุว่าขณะนี้เรากำลังยืนอยู่ที่จุดบันทึก (Commit) ล่าสุดจุดใด หัวข้อนี้เป็นความรู้เสริมสำหรับทำความเข้าใจแนวคิด ไม่จำเป็นต้องใช้งานใน Lab 02)*
  * `git reset --soft <commit>`: เลื่อน HEAD ย้อนหลัง แต่คงโค้ดไว้ใน Staging Area
  * `git reset --hard <commit>`: [ข้อควรระวัง] **อันตราย!** ลบการเปลี่ยนแปลงทั้งหมดทิ้งกลับไปที่จุดนั้น
  * `git revert <commit>`: ปลอดภัยที่สุดสำหรับกิ่งที่ Push ขึ้น Remote แล้ว โดยการสร้าง Commit ใหม่ที่ลบล้างผลลัพธ์ของ Commit เก่า

---

## 6. Best Practices ในการเขียน `.gitignore`

ไฟล์ที่ไม่ควร Commit เข้า Git เด็ดขาด:
1. **Secrets & Environment Variables:** `.env`, `*.pem`, `id_rsa`, `service-account-key.json`
2. **Dependencies & Packages:** `node_modules/`, `venv/`, `__pycache__/`, `.pytest_cache/`
3. **Build Artifacts & Binaries:** `dist/`, `build/`, `*.exe`, `*.pyc`
4. **IDE & OS Metadata:** `.DS_Store`, `Thumbs.db`, `.idea/`, `.vscode/settings.json`

### ตัวอย่าง `.gitignore` มาตรฐานสำหรับโปรเจกต์ Python/DevOps:
```gitignore
# Byte-compiled / optimized files
__pycache__/
*.py[cod]

# Virtual Environment
venv/
.venv/
env/

# Environment Variables & Secrets
.env
.env.local
*.json.key
service-account*.json

# OS specific
.DS_Store
Thumbs.db

# IDE
.idea/
.vscode/
```

---

## 7. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. *(คำถามเสริม - Optional)* ทำไม Git ถึงสามารถบอกได้ว่าไฟล์สองไฟล์มีเนื้อหาเหมือนกันทุกประการ แม้ว่าจะตั้งชื่อไฟล์ต่างกันและอยู่คนละโฟลเดอร์?
2. หากคุณเผลอ Commit ไฟล์ Secret (`api-key.txt`) แล้วทำการลบไฟล์นั้นใน Commit ถัดไป ข้อมูล Secret นั้นปลอดภัยจริงหรือไม่ และเพราะเหตุใด?
3. อธิบายความแตกต่างของผลลัพธ์ระหว่างคำสั่ง `git diff` ธรรมดา กับ `git diff --staged`
