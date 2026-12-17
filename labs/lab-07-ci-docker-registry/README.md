# Lab 07: Container CI Pipeline & GitHub Container Registry (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. เข้าใจบทบาทของ Container Registry ในวงจร CI/CD สำหรับจัดเก็บและกระจาย Software Artifacts
2. สร้าง GitHub Actions Workflow เพื่อ Build และ Publish Container Images สำหรับระบบ **Multi-Tier (PHP Frontend + Python Backend)** ไปยัง **GitHub Container Registry (GHCR)** พร้อมกันผ่าน Matrix Strategy
3. กำหนด Version Tagging อัตโนมัติตาม Git Branch (`main`) และ Git Commit SHA
4. ทดสอบ Pull Images ทั้ง Frontend และ Backend จาก GHCR มารันทำงานร่วมกันบนเครื่อง Windows ผ่าน Docker Compose

---

## ข้อกำหนดการจัดเตรียม Repository สำหรับแล็บนี้
* **รูปแบบการใช้งาน: ทำงานต่อใน Repository เดิมจาก Lab 06 (`devops-my-app`)**
* **คำชี้แจง:** แล็บนี้**ไม่ต้องสร้าง Repository ใหม่** ให้นิสิตเปิดโปรเจกต์ `devops-my-app` ที่มีชุดโค้ด 2-Tier และไฟล์ CI จาก Lab 06 แล้วเพิ่มไฟล์ Workflow ใหม่สำหรับการ Build & Push Container Images ขึ้นสู่ GitHub Container Registry (GHCR) ด้วย Matrix Strategy

---

## พื้นฐานที่ควรรู้ก่อนเริ่มแล็บ

### 1. เปรียบเทียบ `GITHUB_TOKEN` กับ Personal Access Token (PAT)
| รายการ | `GITHUB_TOKEN` | Personal Access Token (PAT Classic) |
| :--- | :--- | :--- |
| **ใช้ที่ไหน** | ภายในไฟล์ Workflow บน GitHub Actions | บนเครื่อง Windows PowerShell (`docker login`) |
| **ต้องสร้างเองหรือไม่** | ไม่ต้อง (GitHub สร้างให้อัตโนมัติและหมดอายุหลังจบงาน) | ต้องสร้างเองจากหน้าการตั้งค่าบัญชี GitHub |
| **สิทธิ์ที่จำเป็น** | `packages: write` (กำหนดในไฟล์ YAML) | `read:packages` (สำหรับ Pull Image ที่เป็น Private) |

### 2. วิธีอ่านตัวแปร `${{ ... }}` ในไฟล์ `docker-publish.yml`
* `${{ env.REGISTRY }}` คือค่า `ghcr.io` ที่ประกาศไว้ด้านบนของไฟล์
* `${{ github.repository }}` คือชื่อ Repository ของนิสิตในรูปแบบ `<username>/<repo-name>`
* `${{ github.actor }}` คือชื่อบัญชี GitHub ของผู้ที่สั่ง Push โค้ด
* `${{ matrix.service }}` และ `${{ matrix.context }}` คือค่าของแต่ละบริการ (`backend` / `frontend`) ที่กำหนดใน `strategy.matrix.include`
* `${{ steps.meta.outputs.tags }}` คือรายการ Image Tags ที่ขั้นตอน `id: meta` สร้างขึ้นอัตโนมัติ (ทั้งชื่อ Branch, SemVer และ Commit SHA) เพื่อส่งต่อให้ขั้นตอน Build & Push

---

## ขั้นตอนการปฏิบัติการ

### 1. เขียนไฟล์ Workflow สำหรับ Publish หลาย Container `.github/workflows/docker-publish.yml`

เปิด VS Code แล้วสร้างไฟล์ `.github/workflows/docker-publish.yml` ในโปรเจกต์:
```yaml
name: Build and Publish Containers to GHCR

on:
  push:
    branches: [ "main" ]
    tags: [ 'v*.*.*' ]

env:
  REGISTRY: ghcr.io

jobs:
  build-and-push:
    name: Build & Push (${{ matrix.service }})
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write

    # ใช้ Matrix Strategy เพื่อสร้าง Image ทั้ง Frontend และ Backend ขนานกัน
    strategy:
      matrix:
        include:
          - service: backend
            context: ./backend
            image_name: ${{ github.repository }}-backend
          - service: frontend
            context: ./frontend
            image_name: ${{ github.repository }}-frontend

    steps:
      - name: 1. Checkout repository
        uses: actions/checkout@v4

      - name: 2. Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: 3. Log in to GitHub Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: 4. Extract Docker metadata (Tags, Labels)
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ matrix.image_name }}
          tags: |
            type=ref,event=branch
            type=semver,pattern={{version}}
            type=sha,format=short

      - name: 5. Build and Push Container Image to GHCR
        uses: docker/build-push-action@v5
        with:
          context: ${{ matrix.context }}
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

---

### 2. Push ขึ้น GitHub และตรวจสอบผลลัพธ์บน GHCR
เปิด PowerShell แล้วรันคำสั่ง:
```powershell
git add .github/workflows/docker-publish.yml
git commit -m "ci: publish both backend and frontend images to ghcr via matrix"
git push origin main
```

1. ไปที่แท็บ **Actions** บน GitHub รอจนกระทั่ง Workflow ทำงานเสร็จสมบูรณ์ (สังเกตเห็นทั้ง `Build & Push (backend)` และ `Build & Push (frontend)` ขึ้นสถานะสีเขียว)
2. ไปที่หน้าหลักของ **GitHub Profile หรือ Repository** ของตนเอง ดูที่แถบขวามือหัวข้อ **Packages**  
   จะพบ Image สองตัวถูกสร้างขึ้นอย่างสวยงาม:
   * `<repo-name>-backend`
   * `<repo-name>-frontend`

> [!IMPORTANT]
> **ข้อควรจำสำหรับ Docker Image URL บน GHCR:**  
> ชื่อ Host และ Username บน Docker Registry **ต้องเป็นตัวพิมพ์เล็กทั้งหมด (lowercase)** เช่น:  
> `ghcr.io/boonchoo/devops-lab-backend:main`  
> `ghcr.io/boonchoo/devops-lab-frontend:main`

---

### 3. ทดสอบ Pull Images จาก GHCR มารันร่วมกันบน Windows

เพื่อให้เห็นภาพการทำงานจริง เราจะดึงอิมเมจจาก Registry มาสร้างเป็นระบบ Multi-Tier บนเครื่อง Windows:

#### ขั้นตอนที่ 3.1: สร้างไฟล์ `docker-compose.ghcr.yml`
สร้างไฟล์สำหรับทดสอบรันอิมเมจจากคลาวด์:
```yaml
version: '3.8'

services:
  backend:
    image: ghcr.io/<YOUR_LOWERCASE_USERNAME>/<REPO_NAME>-backend:main
    container_name: production-tested-backend
    ports:
      - "8080:8080"
    networks:
      - production-network

  frontend:
    image: ghcr.io/<YOUR_LOWERCASE_USERNAME>/<REPO_NAME>-frontend:main
    container_name: production-tested-frontend
    ports:
      - "8000:80"
    environment:
      - BACKEND_URL=http://backend:8080
    depends_on:
      - backend
    networks:
      - production-network

networks:
  production-network:
    driver: bridge
```

#### ขั้นตอนที่ 3.2: ล็อกอินเข้า GHCR (หาก Package เป็น Private)
โดยค่าเริ่มต้น Package ใหม่บน GHCR มักมีสถานะเป็น **Private** หากต้องการ Pull ลงมาบนเครื่อง Windows ให้นิสิตสร้าง **Personal Access Token (Classic)** ตามขั้นตอนต่อไปนี้:
1. คลิกที่รูปโปรไฟล์มุมขวาบนของ GitHub แล้วเลือก **Settings**
2. เลื่อนลงด้านล่างสุดของแถบเมนูซ้ายมือ เลือก **Developer settings**
3. เลือก **Personal access tokens -> Tokens (classic)**
4. กดปุ่ม **Generate new token -> Generate new token (classic)**
5. ตั้งชื่อ Note (เช่น `devops-lab07-ghcr`), กำหนดวันหมดอายุ (Expiration เช่น 30 days), และติ๊กเลือกสิทธิ์ **`read:packages`**
6. กดปุ่ม **Generate token** แล้วคัดลอกรหัสที่ขึ้นต้นด้วย `ghp_...` เก็บไว้ชั่วคราว (หน้าเว็บจะแสดงเพียงครั้งเดียว)

จากนั้นเปิด Windows PowerShell แล้วล็อกอินด้วยคำสั่ง:
```powershell
# ส่ง Token เข้าสู่คำสั่ง docker login ผ่าน Pipe (|) เพื่อความปลอดภัยไม่ให้ติดประวัติคำสั่ง
$env:CR_PAT = "ghp_your_personal_access_token_here"
$env:CR_PAT | docker login ghcr.io -u <YOUR_GITHUB_USERNAME> --password-stdin
```

#### ขั้นตอนที่ 3.3: สั่งรันและทดสอบระบบ
```powershell
# ดึงและรันอิมเมจจาก GHCR
docker compose -f docker-compose.ghcr.yml up -d

# ตรวจสอบสถานะว่าคอนเทนเนอร์ทั้งสองตัวกำลังทำงาน
docker compose -f docker-compose.ghcr.yml ps
```

* **ทดสอบเปิดเว็บในเบราว์เซอร์:**
  เปิดไปที่ `http://localhost:8000`  
  จะเห็นหน้าเว็บ **PHP Frontend** ดึงข้อมูลสถานะจาก **Python Backend** ที่ดึงมาจาก GitHub Container Registry ได้อย่างสมบูรณ์แบบ!

* **คำสั่งหยุดระบบเมื่อทดสอบเสร็จ:**
  ```powershell
  docker compose -f docker-compose.ghcr.yml down
  ```

---

## งานที่ต้องส่ง (Submission)
1. ส่งลิงก์ Packages บน GitHub Container Registry ของตนเอง (ทั้ง Frontend และ Backend)
2. ถ่ายภาพหน้าจอเว็บเบราว์เซอร์ `http://localhost:8000` ที่แสดงหน้าเว็บ PHP เชื่อมต่อกับ Backend ที่ดึงมาจาก GHCR ได้สำเร็จ พร้อมภาพหน้าต่าง PowerShell ที่แสดง `docker compose -f docker-compose.ghcr.yml ps`
