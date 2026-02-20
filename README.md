# Python Concurrency Lab
## การศึกษาและเปรียบเทียบ Thread, Asyncio และ Process Pool ในภาษา Python

---

## บทนำ

โครงงานนี้จัดทำขึ้นเพื่อศึกษาแนวคิดเรื่อง Concurrency (การทำงานพร้อมกัน) ในภาษา Python โดยทดลองใช้งาน 3 วิธีหลัก ได้แก่

- Thread
- Asyncio
- Process Pool

เพื่อเปรียบเทียบลักษณะการทำงาน ความเหมาะสมของแต่ละวิธี และวิเคราะห์ผลกระทบของ Global Interpreter Lock (GIL)

---

## วัตถุประสงค์

1. ศึกษาการทำงานของ Thread ใน Python
2. ศึกษาการเขียนโปรแกรมแบบ Asynchronous ด้วย Asyncio
3. ศึกษาการทำงานแบบหลาย Process ด้วย Process Pool
4. เปรียบเทียบงานประเภท I/O-bound และ CPU-bound
5. วิเคราะห์ความแตกต่างด้านประสิทธิภาพ

---

## โครงสร้างโปรเจกต์

```
python-concurrency-lab/
│
├── thread_example.py
├── asyncio_example.py
├── process_pool_example.py
└── README.md
```

---

# 1️⃣ Thread Example

### หลักการทำงาน
Thread คือการสร้างหน่วยทำงานย่อยหลายตัวภายใน Process เดียวกัน  
ใช้โมดูล `threading` ใน Python

### เหมาะสำหรับ
งานประเภท I/O-bound เช่น
- การอ่านไฟล์
- การเรียกใช้งานเครือข่าย
- งานที่มีการหน่วงเวลา (sleep)

### วิธีรัน

```bash
python thread_example.py
```

### ผลลัพธ์ที่คาดหวัง
แม้จะมี 3 งาน งานละ 2 วินาที  
เวลารวมจะประมาณ 2 วินาที เนื่องจากทำงานพร้อมกัน

---

# 2️⃣ Asyncio Example

### หลักการทำงาน
Asyncio เป็นการเขียนโปรแกรมแบบ Asynchronous โดยใช้

- async
- await
- Event Loop

ทำให้สามารถจัดการงานหลายงานใน Thread เดียวได้โดยไม่ block

### เหมาะสำหรับ
งานประเภท I/O-bound จำนวนมาก เช่น
- Web server
- Network application
- API request หลายรายการ

### วิธีรัน

```bash
python asyncio_example.py
```

---

# 3️⃣ Process Pool Example

### หลักการทำงาน
Process Pool คือการสร้างหลาย Process แยกกัน  
แต่ละ Process มีหน่วยความจำของตัวเอง และสามารถทำงานขนานบนหลาย CPU core ได้

ใช้ `ProcessPoolExecutor` จากโมดูล `concurrent.futures`

### เหมาะสำหรับ
งานประเภท CPU-bound เช่น
- งานคำนวณจำนวนมาก
- งานประมวลผลข้อมูล
- งานที่ใช้ CPU หนัก

### วิธีรัน

```bash
python process_pool_example.py
```

---

# แนวคิดสำคัญ

## I/O-bound Task
คืองานที่ใช้เวลาส่วนใหญ่ในการรอ เช่น
- รออ่านไฟล์
- รอเครือข่าย
- รอฐานข้อมูล

เหมาะกับ:
- Thread
- Asyncio

---

## CPU-bound Task
คืองานที่ใช้เวลาส่วนใหญ่ในการคำนวณ เช่น
- คำนวณตัวเลขจำนวนมาก
- ประมวลผลข้อมูลขนาดใหญ่

เหมาะกับ:
- Process Pool

---

## Global Interpreter Lock (GIL)

Python มีข้อจำกัดที่เรียกว่า GIL (Global Interpreter Lock)

GIL ทำให้ในช่วงเวลาใดเวลาหนึ่ง  
มีเพียงหนึ่ง Thread เท่านั้นที่สามารถประมวลผล Python bytecode ได้

ผลกระทบคือ:
- Thread ไม่สามารถใช้หลาย CPU core ได้จริงสำหรับงานคำนวณหนัก
- Process สามารถแก้ปัญหานี้ได้ เพราะแต่ละ Process มี GIL แยกกัน

---

# ตารางเปรียบเทียบ

| วิธี | เหมาะกับงาน | ใช้หลาย CPU | ความยาก |
|------|-------------|------------|--------|
| Thread | I/O-bound | ❌ | ง่าย |
| Asyncio | I/O-bound | ❌ | ปานกลาง |
| Process Pool | CPU-bound | ✅ | ปานกลาง |

---

# สรุปผลการทดลอง

จากการทดลองพบว่า

- Thread และ Asyncio ช่วยลดเวลารวมของงานที่ต้องรอ
- Process Pool ช่วยเพิ่มประสิทธิภาพในงานคำนวณหนัก
- การเลือกใช้ Concurrency ต้องพิจารณาจากประเภทของงาน
- การเข้าใจ GIL มีความสำคัญต่อการออกแบบระบบ

---

# วิธีใช้งานใน VS Code

1. เปิดโฟลเดอร์โปรเจกต์ใน VS Code
2. เปิด Terminal
3. รันไฟล์แต่ละตัวด้วยคำสั่ง

```bash
python thread_example.py
python asyncio_example.py
python process_pool_example.py
```

4. ดูตัวอย่าง README แบบสวยงามโดยกด

Ctrl + Shift + V

---

# ผู้จัดทำ

ชื่อ: วัชรพล วาระเพียง  
รหัสนักศึกษา: 6810110321  
รายวิชา: BASIC ARTIFICIAL INTELLEGENCE SYSTEMS DEVELOPMENT MODULE  

