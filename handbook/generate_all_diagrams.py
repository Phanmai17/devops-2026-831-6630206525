import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("handbook/images", exist_ok=True)
font_regular_path = ".gemini/skills/thai-docx/fonts/national/THSarabunNew.ttf"
font_bold_path = ".gemini/skills/thai-docx/fonts/national/THSarabunNew Bold.ttf"

def get_font(size, bold=False):
    path = font_bold_path if bold else font_regular_path
    return ImageFont.truetype(path, size)

def draw_rounded_box(draw, xy, fill, outline, width=2, radius=8):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=fill, outline=outline, width=width)

def draw_arrow_h(draw, start, end, color=(51, 65, 85), width=2):
    x1, y1 = start
    x2, y2 = end
    draw.line([x1, y1, x2, y2], fill=color, width=width)
    arrow_size = 6
    draw.polygon([(x2, y2), (x2 - arrow_size, y2 - 4), (x2 - arrow_size, y2 + 4)], fill=color)

def draw_arrow_v(draw, start, end, color=(51, 65, 85), width=2):
    x1, y1 = start
    x2, y2 = end
    draw.line([x1, y1, x2, y2], fill=color, width=width)
    arrow_size = 6
    draw.polygon([(x2, y2), (x2 - 4, y2 - arrow_size), (x2 + 4, y2 - arrow_size)], fill=color)

# -------------------------------------------------------------
# 1. Figure 1: DevOps Evolution & Comparison
# -------------------------------------------------------------
def make_fig_1():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    
    d.text((30, 20), "เปรียบเทียบรูปแบบการส่งมอบซอฟต์แวร์ (Software Delivery Models)", fill=(15, 43, 72), font=f_title)
    
    models = [
        ("1. Waterfall (อดีต)", ["• รอบส่งมอบนาน 6 - 12 เดือน", "• ทำงานเป็นขั้นตอนเด็ดขาด", "• พบข้อผิดพลาดช้าในตอนท้าย"], (241, 245, 249), (148, 163, 184)),
        ("2. Agile (ยุคเปลี่ยนผ่าน)", ["• รอบส่งมอบสั้น 1 - 2 สัปดาห์", "• พัฒนาฟีเจอร์ได้รวดเร็ว", "• ยังมีคอขวดตอนนำขึ้นระบบ"], (224, 242, 254), (56, 189, 248)),
        ("3. DevOps (ยุคปัจจุบัน)", ["• ส่งมอบแบบต่อเนื่อง (CD)", "• ทลายกำแพงระหว่าง Dev & Ops", "• ระบบอัตโนมัติและความปลอดภัย"], (220, 252, 231), (74, 222, 128))
    ]
    
    box_w = 250
    box_h = 200
    y_top = 70
    for i, (title, points, bg, border) in enumerate(models):
        x_left = 40 + i * 290
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 15, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        y_text = y_top + 55
        for p in points:
            d.text((x_left + 15, y_text), p, fill=(51, 65, 85), font=f_body)
            y_text += 35
        if i < 2:
            draw_arrow_h(d, (x_left + box_w + 5, y_top + box_h // 2), (x_left + box_w + 35, y_top + box_h // 2), color=(100, 116, 139), width=3)
            
    img.save("handbook/images/fig_01_devops_flow.png")

# -------------------------------------------------------------
# 2. Figure 2: Git Data Model & Three States
# -------------------------------------------------------------
def make_fig_2():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรม 3 ระดับของ Git (The Three States of Git)", fill=(15, 43, 72), font=f_title)
    
    states = [
        ("Working Directory", "พื้นที่ทำงานในเครื่อง\n(ไฟล์กำลังถูกแก้ไข)", "สถานะ: Modified / Untracked", (254, 242, 242), (248, 113, 113)),
        ("Staging Area (Index)", "พื้นที่จัดเตรียม\n(คัดเลือกไฟล์พร้อมบันทึก)", "สถานะ: Staged", (254, 249, 195), (250, 204, 21)),
        ("Git Repository (.git)", "ฐานข้อมูลประวัติถาวร\n(Snapshot ถูกบันทึกเรียบร้อย)", "สถานะ: Committed", (240, 253, 244), (74, 222, 128))
    ]
    
    box_w = 240
    box_h = 180
    y_top = 80
    for i, (title, desc, status, bg, border) in enumerate(states):
        x_left = 40 + i * 295
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 15, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 15, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 15, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 15, y_top + 130), status, fill=(30, 41, 59), font=f_code)
        
    draw_arrow_h(d, (285, y_top + 70), (330, y_top + 70), color=(15, 43, 72), width=3)
    d.text((285, y_top + 45), "git add", fill=(37, 99, 235), font=f_code)
    
    draw_arrow_h(d, (580, y_top + 70), (625, y_top + 70), color=(15, 43, 72), width=3)
    d.text((580, y_top + 45), "git commit", fill=(37, 99, 235), font=f_code)
    
    img.save("handbook/images/fig_02_git_objects.png")

# -------------------------------------------------------------
# 3. Figure 3: Branching Strategies (Git Flow vs Trunk-Based)
# -------------------------------------------------------------
def make_fig_3():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "เปรียบเทียบกลยุทธ์การแตกกิ่ง: Git Flow และ Trunk-Based Development", fill=(15, 43, 72), font=f_title)
    
    # Left box: Git Flow
    draw_rounded_box(d, [40, 70, 430, 280], fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    d.text((60, 85), "1. Git Flow (หลายกิ่ง วงจรยาว)", fill=(15, 23, 42), font=f_header)
    d.text((60, 120), "• มีกิ่งแยกถาวร: main, develop, release, hotfix", fill=(51, 65, 85), font=f_body)
    d.text((60, 150), "• Feature branch มีอายุยาวนานหลายสัปดาห์", fill=(51, 65, 85), font=f_body)
    d.text((60, 180), "• เหมาะสำหรับซอฟต์แวร์ที่ปล่อยเวอร์ชันเป็นรอบช้า", fill=(51, 65, 85), font=f_body)
    d.text((60, 210), "• ข้อควรระวัง: เสี่ยงเกิด Merge Conflict รุนแรง", fill=(220, 38, 38), font=f_body)
    
    # Right box: Trunk-Based
    draw_rounded_box(d, [470, 70, 860, 280], fill=(240, 253, 244), outline=(134, 239, 172), width=2)
    d.text((490, 85), "2. Trunk-Based Development (DevOps สมัยใหม่)", fill=(15, 23, 42), font=f_header)
    d.text((490, 120), "• ทุกคนทำงานผสานเข้าสู่กิ่งหลัก (Trunk/main)", fill=(51, 65, 85), font=f_body)
    d.text((490, 150), "• กิ่งย่อยมีอายุสั้นมาก (1 - 2 วัน) แล้วรวมกลับ", fill=(51, 65, 85), font=f_body)
    d.text((490, 180), "• กิ่งหลักพร้อม Deploy ขึ้นระบบได้ตลอดเวลา", fill=(51, 65, 85), font=f_body)
    d.text((490, 210), "• ข้อดี: ป้องกัน Merge Conflict, ทำ CI/CD ได้รวดเร็ว", fill=(22, 101, 52), font=f_body)
    
    img.save("handbook/images/fig_03_branching.png")

# -------------------------------------------------------------
# 4. Figure 4: Virtual Machine vs Container Architecture
# -------------------------------------------------------------
def make_fig_4():
    img = Image.new("RGB", (900, 340), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(16, bold=True)
    
    d.text((30, 20), "การเปรียบเทียบสถาปัตยกรรม: Virtual Machine และ Container", fill=(15, 43, 72), font=f_title)
    
    # VM side
    draw_rounded_box(d, [40, 70, 430, 300], fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    d.text((120, 80), "Virtual Machine (Hypervisor)", fill=(15, 23, 42), font=f_header)
    draw_rounded_box(d, [60, 115, 230, 160], fill=(254, 226, 226), outline=(239, 68, 68), width=1)
    d.text((95, 128), "App A + Libs", fill=(153, 27, 27), font=f_code)
    draw_rounded_box(d, [240, 115, 410, 160], fill=(254, 226, 226), outline=(239, 68, 68), width=1)
    d.text((275, 128), "App B + Libs", fill=(153, 27, 27), font=f_code)
    draw_rounded_box(d, [60, 170, 410, 205], fill=(254, 242, 242), outline=(248, 113, 113), width=1)
    d.text((160, 178), "Guest OS (หลาย GBs, บูตช้า)", fill=(185, 28, 28), font=f_code)
    draw_rounded_box(d, [60, 215, 410, 250], fill=(226, 232, 240), outline=(148, 163, 184), width=1)
    d.text((165, 223), "Hypervisor (Type 1 หรือ 2)", fill=(30, 41, 59), font=f_code)
    draw_rounded_box(d, [60, 258, 410, 290], fill=(203, 213, 225), outline=(100, 116, 139), width=1)
    d.text((180, 265), "Physical Hardware", fill=(15, 23, 42), font=f_code)
    
    # Container side
    draw_rounded_box(d, [470, 70, 860, 300], fill=(240, 253, 244), outline=(134, 239, 172), width=2)
    d.text((540, 80), "Container (Docker Engine)", fill=(15, 23, 42), font=f_header)
    draw_rounded_box(d, [490, 115, 660, 160], fill=(220, 252, 231), outline=(34, 197, 94), width=1)
    d.text((525, 128), "App A + Libs", fill=(20, 83, 45), font=f_code)
    draw_rounded_box(d, [670, 115, 840, 160], fill=(220, 252, 231), outline=(34, 197, 94), width=1)
    d.text((705, 128), "App B + Libs", fill=(20, 83, 45), font=f_code)
    draw_rounded_box(d, [490, 170, 840, 205], fill=(187, 247, 208), outline=(74, 222, 128), width=1)
    d.text((580, 178), "Docker Engine (containerd / runc)", fill=(22, 101, 52), font=f_code)
    draw_rounded_box(d, [490, 215, 840, 250], fill=(226, 232, 240), outline=(148, 163, 184), width=1)
    d.text((570, 223), "Host OS Kernel (แชร์ Kernel เดียวกัน)", fill=(30, 41, 59), font=f_code)
    draw_rounded_box(d, [490, 258, 840, 290], fill=(203, 213, 225), outline=(100, 116, 139), width=1)
    d.text((610, 265), "Physical Hardware", fill=(15, 23, 42), font=f_code)
    
    img.save("handbook/images/fig_04_vm_vs_container.png")

# -------------------------------------------------------------
# 5. Figure 5: Multi-Container Architecture with Docker Compose
# -------------------------------------------------------------
def make_fig_5():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรมระบบหลายตู้คอนเทนเนอร์ (Multi-Container Architecture)", fill=(15, 43, 72), font=f_title)
    
    # Outer bridge network box
    draw_rounded_box(d, [40, 70, 860, 290], fill=(248, 250, 252), outline=(148, 163, 184), width=2)
    d.text((60, 85), "User-Defined Bridge Network: app-network (DNS อัตโนมัติด้วย 127.0.0.11)", fill=(71, 85, 105), font=f_code)
    
    # Client outside
    d.text((60, 140), "Browser / Client\n(ภายนอกโฮสต์)", fill=(15, 23, 42), font=f_header)
    draw_arrow_h(d, (170, 170), (230, 170), color=(37, 99, 235), width=3)
    d.text((170, 145), ":8080", fill=(37, 99, 235), font=f_code)
    
    # Service API
    draw_rounded_box(d, [240, 120, 500, 260], fill=(224, 242, 254), outline=(56, 189, 248), width=2)
    d.text((260, 135), "Service: api (FastAPI)", fill=(15, 23, 42), font=f_header)
    d.text((260, 170), "• Port Map: 8080:8000", fill=(51, 65, 85), font=f_body)
    d.text((260, 200), "• Mount: ./src (Live Reload)", fill=(51, 65, 85), font=f_body)
    d.text((260, 230), "• Depends on: db (healthy)", fill=(2, 132, 199), font=f_code)
    
    # Arrow between API and DB
    draw_arrow_h(d, (505, 180), (575, 180), color=(15, 43, 72), width=3)
    d.text((515, 155), ":5432", fill=(15, 43, 72), font=f_code)
    
    # Service DB
    draw_rounded_box(d, [580, 120, 830, 260], fill=(254, 249, 195), outline=(250, 204, 21), width=2)
    d.text((600, 135), "Service: db (PostgreSQL)", fill=(15, 23, 42), font=f_header)
    d.text((600, 170), "• Internal Port: 5432 (ไม่เปิดออกนอก)", fill=(51, 65, 85), font=f_body)
    d.text((600, 200), "• Named Volume: db_data", fill=(51, 65, 85), font=f_body)
    d.text((600, 230), "• Healthcheck: pg_isready", fill=(161, 98, 7), font=f_code)
    
    img.save("handbook/images/fig_05_docker_compose.png")

# -------------------------------------------------------------
# 6. Figure 6: CI Pipeline Workflow
# -------------------------------------------------------------
def make_fig_6():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "วงจรการทำงานของ Continuous Integration Pipeline (GitHub Actions)", fill=(15, 43, 72), font=f_title)
    
    stages = [
        ("1. Git Push / PR", "นักพัฒนาส่งโค้ด\nTrigger เข้าสู่กิ่ง", (241, 245, 249), (148, 163, 184)),
        ("2. Code Quality", "Flake8 & Linter\nตรวจไวยากรณ์โค้ด", (254, 242, 242), (248, 113, 113)),
        ("3. Automated Tests", "Pytest Unit Tests\nวัด Test Coverage", (254, 249, 195), (250, 204, 21)),
        ("4. Container Verify", "Docker Build Test\nตรวจสอบความสมบูรณ์", (224, 242, 254), (56, 189, 248)),
        ("5. Status Check", "ไฟเขียวผ่านเกณฑ์\nอนุญาตให้ Merge", (220, 252, 231), (74, 222, 128))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(stages):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_06_ci_pipeline.png")

# -------------------------------------------------------------
# 7. Figure 7: Container Registry Packaging & Buildx
# -------------------------------------------------------------
def make_fig_7():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "กระบวนการจัดทำ Container Package และการนำขึ้น Registry", fill=(15, 43, 72), font=f_title)
    
    nodes = [
        ("Source Code", "FastAPI App\n+ Dockerfile", (248, 250, 252), (203, 213, 225)),
        ("Docker Buildx", "Multi-Platform\namd64 + arm64", (224, 242, 254), (56, 189, 248)),
        ("Semantic Tagging", "sha-xxxxxx\nv1.0.0 (ไม่ใช่ latest)", (254, 249, 195), (250, 204, 21)),
        ("Container Registry", "GHCR หรือ\nGoogle Artifact", (240, 253, 244), (134, 239, 172)),
        ("Target Cloud", "Cloud Run / GKE\nพร้อม Deploy ทันที", (238, 242, 255), (165, 180, 252))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(nodes):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_07_registry.png")

# -------------------------------------------------------------
# 8. Figure 8: Google Cloud Run Serverless Architecture
# -------------------------------------------------------------
def make_fig_8():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรม Google Cloud Run: Revisions และการแบ่งทราฟฟิก", fill=(15, 43, 72), font=f_title)
    
    # Ingress
    draw_rounded_box(d, [40, 90, 220, 250], fill=(241, 245, 249), outline=(148, 163, 184), width=2)
    d.text((60, 110), "Client Traffic", fill=(15, 23, 42), font=f_header)
    d.text((60, 150), "HTTPS Ingress\n+ Managed SSL\n+ Load Balancer", fill=(51, 65, 85), font=f_body)
    
    draw_arrow_h(d, (225, 170), (290, 170), color=(15, 43, 72), width=3)
    
    # Traffic Splitter
    draw_rounded_box(d, [295, 90, 480, 250], fill=(224, 242, 254), outline=(56, 189, 248), width=2)
    d.text((315, 110), "Traffic Splitter", fill=(15, 23, 42), font=f_header)
    d.text((315, 150), "• 90% ──> Revision 1\n• 10% ──> Revision 2\n(Canary Testing)", fill=(3, 105, 161), font=f_body)
    
    draw_arrow_h(d, (485, 130), (550, 130), color=(34, 197, 94), width=3)
    draw_arrow_h(d, (485, 210), (550, 210), color=(249, 115, 22), width=3)
    
    # Revisions
    draw_rounded_box(d, [555, 80, 850, 165], fill=(240, 253, 244), outline=(74, 222, 128), width=2)
    d.text((575, 95), "Revision 1 (Current Active - 90%)", fill=(20, 83, 45), font=f_header)
    d.text((575, 130), "Container Image: v1.0.0 (Scale: 1-10 instances)", fill=(51, 65, 85), font=f_body)
    
    draw_rounded_box(d, [555, 175, 850, 260], fill=(255, 247, 237), outline=(251, 146, 60), width=2)
    d.text((575, 190), "Revision 2 (New Candidate - 10%)", fill=(154, 52, 18), font=f_header)
    d.text((575, 225), "Container Image: v1.1.0 (Zero-downtime test)", fill=(51, 65, 85), font=f_body)
    
    img.save("handbook/images/fig_08_cloud_run.png")

# -------------------------------------------------------------
# 9. Figure 9: Automated CD Pipeline with Workload Identity
# -------------------------------------------------------------
def make_fig_9():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรม Continuous Deployment ผ่าน Workload Identity Federation (Keyless)", fill=(15, 43, 72), font=f_title)
    
    steps = [
        ("1. Merge to Main", "การรวมโค้ดสำเร็จ\nTrigger CD Job", (248, 250, 252), (203, 213, 225)),
        ("2. OIDC Token", "ขอ Token ชั่วคราว\n(Keyless Auth)", (224, 242, 254), (56, 189, 248)),
        ("3. GCP STS Verify", "Google Cloud ตรวจ\nสิทธิ์ของ Repo", (254, 249, 195), (250, 204, 21)),
        ("4. Deploy Cloud Run", "สร้าง Revision ใหม่\nเชื่อมต่อ Traffic", (240, 253, 244), (134, 239, 172)),
        ("5. Smoke Test", "ยิงคำขอทดสอบ\nยืนยัน HTTP 200", (220, 252, 231), (74, 222, 128))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(steps):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_09_cd_pipeline.png")

# -------------------------------------------------------------
# 10. Figure 10: Terraform IaC Workflow
# -------------------------------------------------------------
def make_fig_10():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "วงจรการทำงานของ Infrastructure as Code (Terraform Workflow)", fill=(15, 43, 72), font=f_title)
    
    steps = [
        ("1. เขียนโค้ด HCL", "main.tf, variables\nกำหนด Desired State", (248, 250, 252), (203, 213, 225)),
        ("2. terraform init", "ดาวน์โหลด Provider\n(เช่น Google Provider)", (224, 242, 254), (56, 189, 248)),
        ("3. terraform plan", "คำนวณส่วนต่าง (Diff)\nแสดงสิ่งที่จะสร้าง/แก้", (254, 249, 195), (250, 204, 21)),
        ("4. terraform apply", "สั่ง Cloud สร้างจริง\nและบันทึก State", (240, 253, 244), (134, 239, 172)),
        ("5. Remote State", "GCS Bucket Backend\nพร้อม State Locking", (238, 242, 255), (165, 180, 252))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(steps):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_10_terraform.png")

# -------------------------------------------------------------
# 11. Figure 11: Kubernetes Architecture
# -------------------------------------------------------------
def make_fig_11():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรมคลัสเตอร์ Kubernetes (Control Plane & Worker Nodes)", fill=(15, 43, 72), font=f_title)
    
    # Control Plane
    draw_rounded_box(d, [40, 70, 420, 290], fill=(241, 245, 249), outline=(148, 163, 184), width=2)
    d.text((60, 85), "Control Plane (สมองสั่งการ)", fill=(15, 23, 42), font=f_header)
    d.text((60, 125), "• kube-apiserver: หน้าด่านรับคำสั่ง", fill=(51, 65, 85), font=f_body)
    d.text((60, 160), "• etcd: ฐานข้อมูลสถานะคลัสเตอร์", fill=(51, 65, 85), font=f_body)
    d.text((60, 195), "• kube-scheduler: จัดสรร Node ให้ Pod", fill=(51, 65, 85), font=f_body)
    d.text((60, 230), "• controller-manager: รักษา Desired State", fill=(51, 65, 85), font=f_body)
    
    draw_arrow_h(d, (425, 180), (475, 180), color=(37, 99, 235), width=3)
    d.text((430, 150), "สั่งการ", fill=(37, 99, 235), font=f_code)
    
    # Worker Nodes
    draw_rounded_box(d, [480, 70, 860, 290], fill=(240, 253, 244), outline=(134, 239, 172), width=2)
    d.text((500, 85), "Worker Nodes (เครื่องประมวลผล)", fill=(15, 23, 42), font=f_header)
    d.text((500, 125), "• kubelet: สื่อสารกับ Control Plane", fill=(51, 65, 85), font=f_body)
    d.text((500, 160), "• kube-proxy: ดูแล Network & Route IP", fill=(51, 65, 85), font=f_body)
    d.text((500, 195), "• containerd: รัน Container ภายใน Pods", fill=(51, 65, 85), font=f_body)
    d.text((500, 230), "• Workloads: Pods, Services, Deployments", fill=(22, 101, 52), font=f_code)
    
    img.save("handbook/images/fig_11_kubernetes.png")

# -------------------------------------------------------------
# 12. Figure 12: Observability Architecture (Prometheus & Grafana)
# -------------------------------------------------------------
def make_fig_12():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรมระบบ Observability (Prometheus, TSDB, และ Grafana)", fill=(15, 43, 72), font=f_title)
    
    stages = [
        ("1. /metrics App", "FastAPI Endpoint\nเปิดรับ Scrape", (248, 250, 252), (203, 213, 225)),
        ("2. Pull Scraper", "Prometheus Server\nดึงข้อมูลทุก 15s", (254, 249, 195), (250, 204, 21)),
        ("3. TSDB Storage", "Time-Series DB\nเก็บบันทึกบนดิสก์", (224, 242, 254), (56, 189, 248)),
        ("4. PromQL Query", "คำนวณ Rate, RPS\nและ Latency p95", (240, 253, 244), (134, 239, 172)),
        ("5. Dashboard", "Grafana Visualization\n+ Slack Alerts", (238, 242, 255), (165, 180, 252))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(stages):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_12_prometheus.png")

# -------------------------------------------------------------
# 13. Figure 13: Distributed Tracing & Correlation
# -------------------------------------------------------------
def make_fig_13():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "การติดตามเส้นทางแบบกระจายศูนย์ (Distributed Tracing & Context Propagation)", fill=(15, 43, 72), font=f_title)
    
    hops = [
        ("Client Request", "คำขอแรกเข้า\nพร้อม Trace ID", (248, 250, 252), (203, 213, 225)),
        ("API Gateway", "รับ traceparent\nสร้าง Span 1 (50ms)", (224, 242, 254), (56, 189, 248)),
        ("Order Service", "ประมวลผลคำสั่ง\nสร้าง Span 2 (120ms)", (254, 249, 195), (250, 204, 21)),
        ("Payment Service", "เรียกธนาคารภายนอก\nสร้าง Span 3 (350ms)", (254, 242, 242), (248, 113, 113)),
        ("Log Correlation", "Trace ID ผูกใน Log\nคลิกดู Error ได้ทันที", (240, 253, 244), (134, 239, 172))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(hops):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_13_tracing.png")

# -------------------------------------------------------------
# 14. Figure 14: DevSecOps Shift-Left Security Pipeline
# -------------------------------------------------------------
def make_fig_14():
    img = Image.new("RGB", (900, 280), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(18, bold=False)
    f_header = get_font(20, bold=True)
    
    d.text((30, 20), "ด่านตรวจความปลอดภัยอัตโนมัติในกระบวนการ DevSecOps (Shift-Left Security)", fill=(15, 43, 72), font=f_title)
    
    gates = [
        ("1. Secret Scan", "Gitleaks / TruffleHog\nตรวจคีย์หลุดใน Git", (254, 242, 242), (248, 113, 113)),
        ("2. SAST Analysis", "Bandit / Semgrep\nตรวจช่องโหว่ในโค้ด", (254, 249, 195), (250, 204, 21)),
        ("3. SCA Dependencies", "pip-audit / Dependabot\nตรวจ CVE ใน Libraries", (254, 243, 199), (245, 158, 11)),
        ("4. Container Scan", "Aqua Trivy Scanner\nสแกน OS Image", (224, 242, 254), (56, 189, 248)),
        ("5. Security Gate", "ผ่านเกณฑ์ปลอดภัย\nบล็อกทันทีถ้าเจอ Critical", (220, 252, 231), (74, 222, 128))
    ]
    
    box_w = 150
    box_h = 140
    y_top = 80
    for i, (title, desc, bg, border) in enumerate(gates):
        x_left = 30 + i * 172
        draw_rounded_box(d, [x_left, y_top, x_left + box_w, y_top + box_h], fill=bg, outline=border, width=2)
        d.text((x_left + 10, y_top + 15), title, fill=(15, 23, 42), font=f_header)
        lines = desc.split("\n")
        d.text((x_left + 10, y_top + 55), lines[0], fill=(51, 65, 85), font=f_body)
        d.text((x_left + 10, y_top + 85), lines[1], fill=(51, 65, 85), font=f_body)
        if i < 4:
            draw_arrow_h(d, (x_left + box_w + 3, y_top + box_h // 2), (x_left + box_w + 18, y_top + box_h // 2), color=(100, 116, 139), width=2)
            
    img.save("handbook/images/fig_14_devsecops.png")

# -------------------------------------------------------------
# 15. Figure 15: Full Capstone Production Architecture
# -------------------------------------------------------------
def make_fig_15():
    img = Image.new("RGB", (900, 320), color=(255, 255, 255))
    d = ImageDraw.Draw(img)
    f_title = get_font(26, bold=True)
    f_body = get_font(20, bold=False)
    f_header = get_font(22, bold=True)
    f_code = get_font(18, bold=True)
    
    d.text((30, 20), "สถาปัตยกรรมระบบส่งมอบซอฟต์แวร์เต็มรูปแบบ (DevOps Capstone Architecture)", fill=(15, 43, 72), font=f_title)
    
    # Box 1: Code & CI
    draw_rounded_box(d, [40, 70, 290, 290], fill=(248, 250, 252), outline=(148, 163, 184), width=2)
    d.text((60, 85), "1. Development & CI", fill=(15, 23, 42), font=f_header)
    d.text((60, 125), "• Git & GitHub PR Flow", fill=(51, 65, 85), font=f_body)
    d.text((60, 160), "• GitHub Actions CI", fill=(51, 65, 85), font=f_body)
    d.text((60, 195), "• Pytest & Flake8 Linter", fill=(51, 65, 85), font=f_body)
    d.text((60, 230), "• Gitleaks & Trivy Scan", fill=(220, 38, 38), font=f_code)
    
    draw_arrow_h(d, (295, 180), (335, 180), color=(37, 99, 235), width=3)
    
    # Box 2: CD & Registry
    draw_rounded_box(d, [340, 70, 590, 290], fill=(224, 242, 254), outline=(56, 189, 248), width=2)
    d.text((360, 85), "2. Delivery & Registry", fill=(15, 23, 42), font=f_header)
    d.text((360, 125), "• Multi-Platform Buildx", fill=(51, 65, 85), font=f_body)
    d.text((360, 160), "• GitHub Container Registry", fill=(51, 65, 85), font=f_body)
    d.text((360, 195), "• Workload Identity (OIDC)", fill=(51, 65, 85), font=f_body)
    d.text((360, 230), "• Terraform IaC Engine", fill=(2, 132, 199), font=f_code)
    
    draw_arrow_h(d, (595, 180), (635, 180), color=(37, 99, 235), width=3)
    
    # Box 3: Cloud & Observability
    draw_rounded_box(d, [640, 70, 860, 290], fill=(240, 253, 244), outline=(134, 239, 172), width=2)
    d.text((660, 85), "3. Cloud & Operations", fill=(15, 23, 42), font=f_header)
    d.text((660, 125), "• Google Cloud Run (Serverless)", fill=(51, 65, 85), font=f_body)
    d.text((660, 160), "• Traffic Split & Rollback", fill=(51, 65, 85), font=f_body)
    d.text((660, 195), "• Prometheus & Grafana", fill=(51, 65, 85), font=f_body)
    d.text((660, 230), "• Structured Cloud Logging", fill=(22, 101, 52), font=f_code)
    
    img.save("handbook/images/fig_15_capstone.png")

if __name__ == "__main__":
    make_fig_1()
    make_fig_2()
    make_fig_3()
    make_fig_4()
    make_fig_5()
    make_fig_6()
    make_fig_7()
    make_fig_8()
    make_fig_9()
    make_fig_10()
    make_fig_11()
    make_fig_12()
    make_fig_13()
    make_fig_14()
    make_fig_15()
    print("All 15 figures generated successfully.")
