# Lab 01: Developer Environment Setup & Tooling (Windows Edition)
**วิชา 03659331-66 การพัฒนา การผสาน และการส่งมอบซอฟต์แวร์แบบต่อเนื่อง**

---

## วัตถุประสงค์
1. ติดตั้งและปรับแต่งสภาพแวดล้อมการทำงานสำหรับวิชา DevOps บนระบบปฏิบัติการ Windows 10/11
2. ติดตั้ง Windows Terminal, PowerShell, Git for Windows, และ Docker Desktop ร่วมกับ WSL 2 Backend
3. จัดการปัญหาเฉพาะทางของ Windows เช่น Line Endings (CRLF vs LF) และ Execution Policy
4. เชื่อมต่อ Git บนเครื่องเข้ากับบัญชี GitHub ผ่าน SSH Key ได้อย่างปลอดภัย

---

## ข้อกำหนดการจัดเตรียมสภาพแวดล้อมสำหรับแล็บนี้
* **เป้าหมายหลักในสัปดาห์ที่ 1:** มุ่งเน้นการติดตั้งและตรวจสอบความพร้อมของเครื่องมือพื้นฐานทั้งหมดบนเครื่อง Windows ของนิสิตให้ทำงานได้สมบูรณ์ (Windows Terminal, VS Code, Git, SSH Key และ Docker Desktop)
* **หมายเหตุเกี่ยวกับ Repository รายวิชา:** สำหรับการสร้างและการเชื่อมโยง Git Repository (รวมถึงการ Clone และการผูก `upstream` เพื่อรับอัปเดตเอกสารจากอาจารย์ผู้สอน) จะดำเนินการอย่างเป็นขั้นตอนใน **Lab 02** หลังจากนิสิตได้เรียนรู้คำสั่งพื้นฐานของ Git แล้ว เพื่อไม่ให้เกิดความสับสนในสัปดาห์แรก

---

## พื้นฐานที่ควรรู้ก่อนเริ่ม (10-15 นาที)
1. **Terminal และ Path (ตำแหน่งไฟล์):** ใน PowerShell สัญลักษณ์ `~` หรือ `$HOME` หมายถึงโฟลเดอร์หลักของผู้ใช้ (เช่น `C:\Users\<ชื่อผู้ใช้>`) คำสั่งพื้นฐานที่ใช้บ่อย ได้แก่ `pwd` (ดูโฟลเดอร์ปัจจุบัน), `ls` (ดูรายการไฟล์), `cd` (ย้ายโฟลเดอร์) และ `mkdir` (สร้างโฟลเดอร์ใหม่)
2. **การทำงานของ SSH Key (Public Key vs Private Key):** แทนที่จะต้องพิมพ์รหัสผ่าน GitHub ทุกครั้ง เราจะสร้างคู่กุญแจเข้ารหัส 2 ดอก
   * **Public Key (`id_ed25519.pub`):** เปรียบเหมือน **"แม่กุญแจ"** ที่นิสิตนำไปฝากแขวนไว้บนบัญชี GitHub (เปิดเผยได้)
   * **Private Key (`id_ed25519`):** เปรียบเหมือน **"ลูกกุญแจ"** ที่เก็บไว้เฉพาะในเครื่องคอมพิวเตอร์ของนิสิตเท่านั้น (**ห้ามส่งต่อหรือเผยแพร่ให้ผู้อื่นโดยเด็ดขาด**)
3. **WSL 2 คืออะไร:** คอนเทนเนอร์ Docker ส่วนใหญ่ในโลกการทำงานจริงรันอยู่บนระบบปฏิบัติการ Linux ดังนั้นบน Windows จึงต้องมีชั้นจำลอง Linux ขนาดเล็กที่เรียกว่า **WSL 2** ทำงานอยู่เบื้องหลังเพื่อให้รัน Linux Container ได้อย่างราบรื่น

---

## ภาพรวมสภาพแวดล้อมการเรียนบน Windows

ในรายวิชานี้ นิสิตจะใช้ **Windows 10 หรือ Windows 11 (64-bit)** เป็นระบบปฏิบัติการหลัก โดยมีสถาปัตยกรรมการทำงานดังนี้:
* **Host OS (Windows):** รัน Visual Studio Code, Git, และเป็นจุดควบคุมหลัก
* **Terminal & Shell:** ใช้ **Windows Terminal** ร่วมกับ **PowerShell** (หรือ Git Bash)
* **Virtualization Layer (WSL 2):** ทำหน้าที่เป็น Linux Subsystem ประสิทธิภาพสูง เบื้องหลังการทำงานของ Docker Engine
* **Container Engine:** **Docker Desktop for Windows** โดยเปิดใช้งาน WSL 2 Backend เพื่อให้รัน Linux Containers ได้อย่างราบรื่น

---

## เครื่องมือที่ต้องติดตั้งใน Lab นี้

### 0. ติดตั้ง Windows Terminal & ปรับแต่ง PowerShell
Windows Terminal ช่วยให้นิสิตใช้งาน Command Line ได้อย่างสะดวก มีแท็บ รองรับ Unicode และฟอนต์ภาษาไทยได้ดี
1. **ติดตั้ง Windows Terminal:**
   * ติดตั้งผ่าน Microsoft Store หรือเปิด PowerShell แล้วพิมพ์:
     ```powershell
     winget install Microsoft.WindowsTerminal
     ```
2. **ปลดล็อก PowerShell Execution Policy:**
   * เพื่อให้สามารถรันสคริปต์สภาพแวดล้อม (เช่น Python Virtual Environment) ได้ ให้เปิด PowerShell แล้วรันคำสั่ง:
     ```powershell
     Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
     ```
   * กด `Y` เพื่อยืนยัน

---

### 1. ติดตั้ง Visual Studio Code
1. ดาวน์โหลดตัวติดตั้งจาก [https://code.visualstudio.com/](https://code.visualstudio.com/) หรือสั่งผ่าน winget:
   ```powershell
   winget install Microsoft.VisualStudioCode
   ```
2. **Extensions สำคัญที่ต้องติดตั้ง:**
   * `Docker` (by Microsoft) - ดูและจัดการ Container, Image, Volume ใน VS Code
   * `GitLens` (by GitKraken) - ตรวจสอบประวัติการเขียนโค้ดแต่ละบรรทัด
   * `YAML` (by Red Hat) - ตรวจสอบความถูกต้องของไวยากรณ์ไฟล์ Config
   * `HashiCorp Terraform` - ตัวช่วยเขียนโค้ด Infrastructure as Code
   * `WSL` (by Microsoft) - ช่วยเปิดและแก้ไขไฟล์ภายใน WSL 2 โดยตรง

---

### 2. ติดตั้ง Git for Windows และแก้ปัญหา Line Endings
1. **ติดตั้ง Git for Windows:**
   ```powershell
   winget install Git.Git
   ```
   *(หรือดาวน์โหลดตัวติดตั้งจาก [https://git-scm.com/download/win](https://git-scm.com/download/win))*

2. **ตั้งค่าข้อมูลประจำตัว:**
   ```powershell
   git config --global user.name "ชื่อ-นามสกุล นิสิต"
   git config --global user.email "your.ku.email@ku.th"
   git config --global init.defaultBranch main
   ```

3. **สำคัญมากสำหรับผู้ใช้ Windows: การตั้งค่า Line Endings (CRLF vs LF):**
   > [!IMPORTANT]
   > Windows ใช้ตัวสิ้นสุดบรรทัดแบบ `CRLF` (`\r\n`) แต่ระบบปฏิบัติการ Linux และ Docker Container คาดหวังแบบ `LF` (`\n`)  
   > หากไฟล์สคริปต์ (`.sh`) หรือไฟล์คอนฟิกมี `\r` ปนอยู่ เมื่อนำไปรันในคอนเทนเนอร์จะเกิดข้อผิดพลาดรุนแรง เช่น `\r: command not found` หรือ `exec /entrypoint.sh: no such file or directory`

   ตั้งค่าให้ Git แปลงบรรทัดเป็น LF เสมอเมื่อ Push เข้า Repository:
   ```powershell
   git config --global core.autocrlf true
   ```

---

### 3. ตั้งค่าการเชื่อมต่อ GitHub ด้วย SSH Key บน Windows
การใช้ SSH Key ช่วยให้นิสิต Push/Pull โค้ดได้โดยไม่ต้องพิมพ์รหัสผ่านซ้ำๆ

1. **สร้างคู่คีย์ (Public / Private Key) ใน PowerShell:**
   ```powershell
   ssh-keygen -t ed25519 -C "your.ku.email@ku.th"
   ```
   * เมื่อระบบถามไฟล์ปลายทาง ให้กด `Enter` ผ่าน (จะบันทึกที่ `$HOME\.ssh\id_ed25519`)
   * เมื่อระบบถาม Passphrase ให้กด `Enter` 2 ครั้ง (ไม่ต้องใส่รหัสผ่าน)

2. **ดูค่า Public Key เพื่อนำไปลงทะเบียนบน GitHub:**
   ```powershell
   Get-Content ~\.ssh\id_ed25519.pub
   ```
   * คัดลอกข้อความทั้งหมดที่ปรากฏ (เริ่มต้นด้วย `ssh-ed25519 AAAA...`)

3. **นำไปผูกกับบัญชี GitHub:**
   * ไปที่เบราว์เซอร์ เข้าลิงก์ [GitHub Settings -> SSH and GPG keys](https://github.com/settings/keys)
   * คลิกปุ่มสีเขียว **New SSH key**
   * ตั้งชื่อ Title เช่น `Windows-Laptop` แล้วนำข้อความคีย์ที่คัดลอกมาวางลงในช่อง **Key**
   * คลิก **Add SSH key**

4. **ทดสอบการเชื่อมต่อใน PowerShell:**
   ```powershell
   ssh -T git@github.com
   ```
   *(หากมีข้อความถาม `Are you sure you want to continue connecting (yes/no/[fingerprint])?` ให้พิมพ์ `yes` แล้วกด Enter)*
   * **ผลลัพธ์ที่ถูกต้อง:** `Hi <username>! You've successfully authenticated, but GitHub does not provide shell access.`

---

### 4. ติดตั้ง Docker Desktop ร่วมกับ WSL 2 Backend

#### ขั้นตอนที่ 4.1: ตรวจสอบและเปิดใช้งาน CPU Virtualization
1. กด `Ctrl + Shift + Esc` เพื่อเปิด **Task Manager**
2. เลือกแท็บ **Performance** -> คลิกเลือก **CPU**
3. ดูมุมขวาล่าง หัวข้อ **Virtualization:** ต้องขึ้นสถานะเป็น **Enabled**
   *(หากขึ้น Disabled ให้นิสิต Restart เครื่องแล้วเข้าไปเปิด Intel VT-x หรือ AMD SVM ในหน้า BIOS/UEFI)*

#### ขั้นตอนที่ 4.2: ติดตั้งหรืออัปเดต WSL 2
เปิด PowerShell (ด้วยสิทธิ์ Administrator) แล้วรัน:
```powershell
wsl --install
# หรือหากมี WSL อยู่แล้ว ให้อัปเดตเป็นรุ่นล่าสุด
wsl --update
```
* หากระบบแจ้งให้ Restart คอมพิวเตอร์ ให้ทำทันทีก่อนทำขั้นตอนถัดไป

#### ขั้นตอนที่ 4.3: ติดตั้ง Docker Desktop
1. ติดตั้งผ่านคำสั่ง:
   ```powershell
   winget install Docker.DockerDesktop
   ```
   *(หรือดาวน์โหลดตัวติดตั้งจาก [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/))*
2. ในระหว่างการติดตั้ง ตรวจสอบให้แน่ใจว่าได้ทำเครื่องหมายถูกที่ช่อง **"Use WSL 2 instead of Hyper-V (recommended)"**
3. เมื่อติดตั้งเสร็จ ให้เปิดโปรแกรม **Docker Desktop** ขึ้นมา รอจนกระทั่งไอคอนปลาวาฬที่มุมล่างซ้ายเปลี่ยนเป็นสีเขียว (`Engine running`)

#### ขั้นตอนที่ 4.4: ตรวจสอบความถูกต้องของการติดตั้ง Docker
เปิด PowerShell แล้วรันชุดคำสั่งทดสอบ:
```powershell
docker --version
docker compose version
docker run --rm hello-world
```
* หากปรากฏข้อความ `Hello from Docker! This message shows that your installation appears to be working correctly.` แสดงว่าพร้อมใช้งานแล้ว!

> [!NOTE]
> **ทางเลือกสำรองกรณีเครื่องไม่สามารถเปิด Virtualization หรือติดตั้ง WSL 2 ได้:** หากโน้ตบุ๊กของนิสิตมีข้อจำกัดด้านฮาร์ดแวร์ (เช่น RAM น้อยกว่า 8GB หรือไม่สามารถเข้า BIOS เพื่อเปิด Virtualization ได้) ให้แจ้งอาจารย์ผู้สอนเพื่อใช้งานสภาพแวดล้อมบนคลาวด์ผ่าน **GitHub Codespaces** (ซึ่งรวมอยู่ในสิทธิ์ GitHub Student Developer Pack) เป็นทางเลือกสำรองในการทำแล็บ

---

## งานที่ต้องส่ง (Submission)
ถ่ายภาพหน้าจอ Windows Terminal (PowerShell) แสดงผลลัพธ์ของ 3 คำสั่งต่อไปนี้อย่างครบถ้วน:
1. `git --version` และ `git config --get core.autocrlf`
2. `ssh -T git@github.com`
3. `docker run --rm hello-world`

ส่งภาพหน้าจอลงในแบบฟอร์มส่งงานประจำสัปดาห์บน MS Teams

---

## ภาคผนวก (Optional): การควบคุมการใช้ RAM ของ WSL 2 สำหรับเครื่องที่ RAM จำกัด
โดยค่าเริ่มต้น WSL 2 อาจใช้หน่วยความจำ (RAM) ของ Windows สูงถึง 50-80% ของเครื่อง หากนิสิตพบว่าเครื่องทำงานช้าหรือค้างขณะเปิด Docker Desktop สามารถจำกัดการใช้ RAM ได้โดยสร้างไฟล์ `.wslconfig` ไว้ที่โฟลเดอร์ผู้ใช้ (ทำเฉพาะกรณีจำเป็น ไม่บังคับสำหรับการส่งงาน):
1. เปิด PowerShell แล้วรันคำสั่งสร้างไฟล์คอนฟิก (ตัวอย่างจำกัดไว้ที่ 4GB):
   ```powershell
   @"
   [wsl2]
   memory=4GB
   processors=2
   "@ | Out-File -FilePath "$env:USERPROFILE\.wslconfig" -Encoding ascii
   ```
2. รีสตาร์ต WSL 2 ด้วยคำสั่ง:
   ```powershell
   wsl --shutdown
   ```
   *(แล้วเปิดโปรแกรม Docker Desktop ใหม่อีกครั้ง)*
