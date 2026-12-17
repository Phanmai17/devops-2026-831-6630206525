# Week 07: Automated Container Build & Package Registry (GHCR & Artifact Registry)

> **วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง (DevOps & CI/CD)**  
> **ภาควิชาวิทยาการคอมพิวเตอร์และสารสนเทศ คณะวิทยาศาสตร์ ศรีราชา มหาวิทยาลัยเกษตรศาสตร์**

---

## 1. Learning Objectives (วัตถุประสงค์การเรียนรู้)
เมื่อนิสิตศึกษาเนื้อหาประจำสัปดาห์นี้แล้ว จะสามารถ:
1. **เข้าใจบทบาทของ Container Registry:** เปรียบเทียบระหว่าง Docker Hub, GitHub Container Registry (GHCR) และ Google Artifact Registry (GAR)
2. **เข้าใจกลไกการยืนยันตัวตนแบบปลอดภัย:** การใช้ `GITHUB_TOKEN` อัตโนมัติใน GitHub Actions โดยไม่ต้องใช้รหัสผ่านส่วนตัว
3. **ใช้พลังของ Docker Buildx & BuildKit:** การคอมไพล์ Image รองรับสถาปัตยกรรมแบบ Multi-Platform (`linux/amd64` และ `linux/arm64`)
4. **ออกแบบกลยุทธ์การตั้ง Image Tags (Tagging Strategy):** Semantic Versioning (`v1.0.0`), Git Commit SHA (`sha-abc1234`), และเข้าใจว่าทำไม `:latest` จึงเป็น Anti-pattern ใน Production
5. **เขียน GitHub Actions Workflow เพื่อ Build และ Push Container Image ขึ้น Registry อัตโนมัติเมื่อ Merge โค้ด**

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10 นาที)

### 1. อุปมาเปรียบเทียบเพื่อให้เห็นภาพระบบ
* **Git Repository เทียบกับ Container Registry เปรียบเสมือน "สมุดสูตรอาหารกับโกดังอาหารสำเร็จรูป":**
  * **GitHub Repository** เหมือน **สมุดสูตรอาหารและวัตถุดิบ (Source Code)** ที่นักพัฒนาแก้ไขร่วมกัน
  * **Container Registry (เช่น GHCR / Artifact Registry)** เหมือน **โกดังจัดเก็บอาหารแช่แข็งสำเร็จรูปพร้อมอุ่น (Docker Image)** ที่ผ่านการปรุงและทดสอบจาก CI เรียบร้อยแล้ว พร้อมติดฉลากรหัสผลิตชัดเจนเพื่อให้เซิร์ฟเวอร์ดึงไปรันได้ทันที
* **ปัญหาของ Tag `:latest` เปรียบเสมือน "การสั่งยาโดยไม่ระบุเลขรุ่น (Lot)":** หากสั่งเพียงว่า "เอาขวดล่าสุด" เมื่อเกิดอาการแพ้ยาจะไม่สามารถย้อนกลับไปตรวจสอบหรือเรียกคืนรุ่นก่อนหน้าได้อย่างแม่นยำ

### 2. เปรียบเทียบสิทธิ์การเข้าถึง: `GITHUB_TOKEN` vs Personal Access Token (PAT)

| หัวข้อเปรียบเทียบ | `GITHUB_TOKEN` | Personal Access Token (PAT Classic) |
| :--- | :--- | :--- |
| **ผู้ใช้งานหลัก** | หุ่นยนต์ (GitHub Actions Runner) | ตัวนิสิตเอง (บนเครื่อง Windows ผ่าน `docker login`) |
| **การสร้างและอายุการใช้งาน** | GitHub สร้างให้อัตโนมัติ และหมดอายุทันทีเมื่อ Workflow จบ | นิสิตต้องกดสร้างเองในเมนู Settings และมีอายุตามที่กำหนด |
| **ความปลอดภัย** | สูงมาก (จำกัดสิทธิ์เฉพาะใน Workflow เช่น `packages: write`) | ต้องเก็บรักษาเป็นความลับ ห้าม Commit ขึ้น GitHub เด็ดขาด |

### 3. วิธีอ่านตัวแปร Expression `${{ ... }}` ใน GitHub Actions
* `${{ env.REGISTRY }}` — ดึงค่าตัวแปรที่ประกาศไว้ในบล็อก `env:`
* `${{ secrets.GITHUB_TOKEN }}` — ดึงค่าความลับจากระบบ Secrets ของ GitHub
* `${{ github.repository }}` และ `${{ github.actor }}` — ดึงชื่อ Repository (`username/repo`) และชื่อผู้ใช้ที่สั่งรัน Workflow
* `${{ matrix.service }}` — ดึงค่าของรอบการทำงานปัจจุบันจาก `strategy.matrix`
* `${{ steps.meta.outputs.tags }}` — ดึงผลลัพธ์ (Output) ที่ขั้นตอนชื่อ `id: meta` สร้างไว้มาส่งต่อให้ขั้นตอนถัดไป

---

## 2. Container Registries Comparison

Container Registry คือคลังจัดเก็บและแจกจ่าย OCI Container Images:

```text
  +---------------------------------------------------------------------------------+
  |                       Developer / CI Pipeline (Producer)                        |
  +---------------------------------------------------------------------------------+
                                      │ docker push
                                      ▼
  +─────────────────────────────────────────────────────────────────────────────────+
  |                             CONTAINER REGISTRY                                  |
  |                                                                                 |
  |  • GitHub Packages (GHCR): ghcr.io/<org>/<app> (ฟรีสำหรับ Public, ผูกกับ Repo)    |
  |  • Google Artifact Registry: <region>-docker.pkg.dev/<project>/<repo>/<app>     |
  |  • Docker Hub: docker.io/<user>/<app>                                           |
  +─────────────────────────────────────────────────────────────────────────────────+
                                      │ docker pull
                                      ▼
  +---------------------------------------------------------------------------------+
  |                     Production Cluster / Cloud Run (Consumer)                   |
  +---------------------------------------------------------------------------------+
```

---

## 3. กลยุทธ์การตั้ง Image Tag (Tagging Strategy)

หนึ่งในข้อผิดพลาดร้ายแรงที่สุดในวงการ DevOps คือการใช้ **`:latest`** บนระบบ Production!

### ทำไม `:latest` จึงเป็น Anti-pattern ใน Production?
1. **ไม่สามารถทำซ้ำได้ (Non-deterministic):** คำว่า `:latest` เป็นเพียง Pointer ที่เปลี่ยนค่าได้ตลอดเวลา วันนี้รันได้ พรุ่งนี้อาจพัง
2. **Rollback ไม่ได้:** หากเกิดข้อผิดพลาด คุณไม่รู้ว่าเวอร์ชันก่อนหน้าคือโค้ดชุดไหน
3. **Container Engine Caching:** บางระบบจะไม่ดึง Image ใหม่ถ้าพบว่ามีชื่อ `:latest` อยู่ในเครื่องแล้ว

### กลยุทธ์การตั้ง Tag ที่แนะนำในระดับสากล:
```text
  1. Git Commit SHA: ghcr.io/my-org/my-app:sha-7b3f9a1
     • จุดเด่น: ตรวจสอบย้อนกลับ (Traceability) ได้ 100% ว่า Image นี้สร้างมาจาก Commit ไหน

  2. Semantic Version: ghcr.io/my-org/my-app:v1.2.0 (และ v1.2, v1)
     • จุดเด่น: ใช้งานง่าย ชัดเจนสำหรับ Production Release

  3. Branch Name: ghcr.io/my-org/my-app:main หรือ staging
     • จุดเด่น: สำหรับใช้ทดสอบใน Non-production environments
```

---

## 4. Docker Buildx & Multi-Platform Architecture (ระดับแนวคิด / Conceptual / Optional)

> [!NOTE]
> หัวข้อนี้เป็นเนื้อหาระดับแนวคิด (Conceptual / Optional) เพื่อให้เข้าใจปัญหาความต่างของสถาปัตยกรรม CPU ในการทำงานจริง โดยในปฏิบัติการ Lab 07 จะเน้นการ Build บน `ubuntu-latest` (`linux/amd64`) เป็นหลัก

ปัจจุบัน Developer มักใช้เครื่อง Apple Silicon (ชิป ARM64 เช่น M1/M2/M3) แต่เซิร์ฟเวอร์บน Cloud ส่วนใหญ่เป็นชิป Intel/AMD (x86_64 หรือ AMD64)

> [ข้อควรระวัง] หาก Build บนชิป Apple Silicon แล้ว Push ขึ้น Cloud ตรงๆ Server อาจจะรันไม่ขึ้นและฟ้อง Error: **`exec /bin/sh: exec format error`**

**ทางแก้:** ใช้ **Docker Buildx** ร่วมกับ QEMU เพื่อ Build ให้รองรับทั้งสองสถาปัตยกรรมพร้อมกัน:
```yaml
- name: Set up QEMU
  uses: docker/setup-qemu-action@v3

- name: Set up Docker Buildx
  uses: docker/setup-buildx-action@v3

- name: Build and Push Multi-arch Image
  uses: docker/build-push-action@v5
  with:
    platforms: linux/amd64,linux/arm64
    push: true
    tags: ghcr.io/${{ github.repository }}:latest
```

---

## 5. ตัวอย่าง Workflow การ Build & Push ขึ้น GHCR

```yaml
name: Build and Push to GHCR

on:
  push:
    branches: [ "main" ]
    tags: [ 'v*.*.*' ]

# กำหนดสิทธิ์ให้ GITHUB_TOKEN สามารถเขียน Packages ได้
permissions:
  contents: read
  packages: write

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    steps:
      - name: 1. Checkout Code
        uses: actions/checkout@v4

      - name: 2. Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: 3. Log in to GitHub Container Registry (GHCR)
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: 4. Extract Metadata & Generate Tags
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}
          tags: |
            type=sha,format=short,prefix=sha-
            type=ref,event=branch
            type=semver,pattern={{version}}

      - name: 5. Build and Push Container Image
        uses: docker/build-push-action@v5
        with:
          context: ./sample-app
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

---

## 6. Review Questions (คำถามทบทวนประจำสัปดาห์)
1. เพราะเหตุใดการใช้ `secrets.GITHUB_TOKEN` ในการ Login เข้า GHCR จึงปลอดภัยกว่าการสร้าง Personal Access Token (PAT) มาใส่เป็น Secret ด้วยตนเอง?
2. หากคุณต้องการให้ทีม Operations สามารถ Rollback ระบบกลับไปยังเวอร์ชันก่อนหน้าได้ทันทีเมื่อเกิดเหตุฉุกเฉิน คุณควรเลือกใช้ Image Tag รูปแบบใด?
3. Docker Build Cache ชนิด `type=gha` (GitHub Actions Cache) ช่วยแก้ปัญหาความเร็วในการรัน `docker build` บน Cloud Runner ได้อย่างไร?
