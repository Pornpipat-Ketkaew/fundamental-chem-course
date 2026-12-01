# เคมีพื้นฐาน · Fundamental Chemistry (บทที่ 10–14)

คอร์สเรียนออนไลน์ภาษาไทย เรียบเรียงจากสไลด์วิชา Fundamental Chemistry บทที่ 10–14 พร้อมโจทย์ตัวอย่างและวิธีทำทีละขั้นทุกข้อ

| บท | หัวข้อ |
|---|---|
| [10](ch10.html) | จลนศาสตร์เคมี (Chemical Kinetics) |
| [11](ch11.html) | อุณหเคมี (Thermochemistry) |
| [12](ch12.html) | กรดและเบส (Acids and Bases) |
| [13](ch13.html) | เคมีนิวเคลียร์ (Nuclear Chemistry) |
| [14](ch14.html) | เคมีอินทรีย์เบื้องต้น (Intro to Organic Chemistry) |
| [Σ](formulas.html) | สรุปสูตรทุกบท |

**เปิดออนไลน์:** https://pornpipat-ketkaew.github.io/fundamental-chem-course/

## โครงสร้าง

| ไฟล์ | คืออะไร |
|---|---|
| `src/*.html` | เนื้อหาแต่ละบท (แก้ที่นี่) |
| `build.py` | ห่อเนื้อหาด้วยแถบเมนู/สารบัญ แล้วเขียนหน้าเว็บไว้ที่ราก repo — รัน `python3 build.py` หลังแก้ `src/` |
| `assets/style.css`, `assets/app.js` | หน้าตาและการทำงาน (ธีมมืด/สว่าง, ค้นหา, เปิด/ปิดเฉลย, สารบัญตามตำแหน่งที่อ่าน) |
| `assets/vendor/` | KaTeX + mhchem (สมการ/สมการเคมี) และ SmilesDrawer (วาดโครงสร้างโมเลกุล) เก็บไว้ในเครื่องเพื่อเปิดได้โดยไม่พึ่ง CDN |

เขียนสมการด้วย `\( ... \)` / `\[ ... \]` และสมการเคมีด้วย `\ce{...}` · วาดโมเลกุลด้วย `<svg data-smiles="CCO"></svg>`
