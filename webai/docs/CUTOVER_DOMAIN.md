# คู่มือขั้นตอนการสลับโดเมน (Domain Cutover Manual) — openchat.sbs

> **หลักการสำคัญ:** **โดเมนหนึ่งโดเมนสามารถชี้ไปยังบริการปลายทางได้เพียงที่เดียวในเวลาเดียวกัน**  
> ปัจจุบัน โดเมน `openchat.sbs` ชี้ผ่าน Cloudflare Tunnel บนเครื่อง Windows นี้ (`C:\Users\KC_Ketwilai\.cloudflared\config.yml`) ไปยังเซิร์ฟเวอร์ที่รันบนพอร์ต **5005** (`http://127.0.0.1:5005`)

---

## 1. สถานะระบบปัจจุบัน
- **Cloudflare Tunnel:** ทำงานเป็น Windows Process บนเครื่องนี้ (Tunnel ID: `9d511812-032f-4aa8-bcc8-b62dffd51d80`)
- **การ Map ปัจจุบัน:** `https://openchat.sbs` ➔ `http://127.0.0.1:5005`
- **โปรเจกต์สโคปวิทยานิพนธ์ (ใหม่):** อยู่ที่ `C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai-thesis`

---

## 2. ขั้นตอนการสลับระบบมายังโปรเจกต์สโคป (ผู้ใช้ดำเนินการเอง)

มี 2 ทางเลือกในการสลับ:
- **วิธีที่ 1 (แนะนำ - ไม่ต้องแก้ config tunnel):** รันโปรเจกต์สโคปบนพอร์ต **5005** แทนโปรเจกต์เดิม
- **วิธีที่ 2:** รันโปรเจกต์สโคปบนพอร์ตอื่น (เช่น 5105) แล้วแก้ไฟล์คอนฟิกของ tunnel ให้ชี้พอร์ตใหม่

### วิธีที่ 1: สลับโดยใช้พอร์ตเดิม 5005 (ง่ายและปลอดภัยที่สุด)

#### ขั้นตอนที่ 1: หยุดโปรเจกต์หลักเดิม
1. หากมีหน้าต่าง CMD/Terminal หรือสคริปต์ `Run_OrgChat.bat` / `Run_OrgChat_Supervised.bat` ของโปรเจกต์หลักเปิดอยู่ ให้กด `Ctrl + C` เพื่อหยุดการทำงาน
2. ตรวจสอบว่าพอร์ต 5005 ว่างแล้ว โดยรันคำสั่งใน PowerShell:
   ```powershell
   netstat -ano | findstr ':5005 .*LISTENING'
   ```
   (ต้องไม่มีผลลัพธ์แสดงว่าพอร์ตว่าง)

#### ขั้นตอนที่ 2: เริ่มการทำงานของโปรเจกต์สโคป (orgchat-ai-thesis)
1. เปิดโฟลเดอร์ `C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai-thesis`
2. ดับเบิลคลิกไฟล์ **`Run_OrgChat_Supervised.bat`** หรือรันผ่าน PowerShell:
   ```powershell
   cd "C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai-thesis"
   .\Run_OrgChat_Supervised.bat
   ```
3. เซิร์ฟเวอร์จะสตาร์ทขึ้นมาบนพอร์ต 5005 และ Cloudflare Tunnel จะส่งทราฟฟิกจาก `openchat.sbs` มาที่โปรเจกต์ใหม่ทันที

---

### วิธีที่ 2: สลับโดยเปลี่ยนพอร์ตใน Cloudflare Tunnel (หากต้องการรันขนานกันคนละพอร์ต)

1. กำหนดพอร์ตของโปรเจกต์ใหม่ใน `orgchat-ai-thesis\webai\.env` เช่น `PORT=5105`
2. เปิดไฟล์คอนฟิก Cloudflare: `%USERPROFILE%\.cloudflared\config.yml`
3. แก้ไขบรรทัด service ให้ชี้พอร์ตใหม่:
   ```yaml
   ingress:
     - hostname: openchat.sbs
       service: http://127.0.0.1:5105
     - service: http_status:404
   ```
4. รีสตาร์ทบริการหรือโปรเซส `cloudflared`

---

## 3. เช็กลิสต์การตรวจรับหลังการสลับ (Post-Cutover Checklist)

### 3.1 ตรวจสอบ API สุขภาพและหน้าหลัก
- เปิดเบราว์เซอร์ไปที่: `https://openchat.sbs/health`
  - ผลลัพธ์ต้องได้: `{"db": true, "db_type": "sqlite", "status": "ok", "version": "1.10.0-STABLE"}`
- เปิดเบราว์เซอร์ไปที่: `https://openchat.sbs/login`
  - ตรวจสอบว่าหน้าเว็บโหลดได้ถูกต้อง ธีมสว่าง และแสดงชื่อระบบชัดเจน

### 3.2 ตรวจสอบ LINE Webhook (Verify)
1. เข้าสู่ระบบ [LINE Developers Console](https://developers.line.biz/)
2. เลือก Messaging API Channel ของคุณ
3. ในแท็บ **Messaging API** เลื่อนไปที่หัวข้อ **Webhook settings**:
   - Webhook URL ต้องระบุเป็น: `https://openchat.sbs/callback`
   - คลิกปุ่ม **Verify** ➔ ต้องขึ้นสถานะ **Success**
4. ทดสอบส่งข้อความหา LINE Bot จากโทรศัพท์มือถือ เพื่อยืนยันว่า AI ตอบกลับข้อความ

### 3.3 ตรวจสอบ Google OAuth2 Redirect
1. เข้าสู่ระบบ [Google Cloud Console](https://console.cloud.google.com/) ➔ APIs & Services ➔ Credentials
2. ในส่วน **Authorized redirect URIs** ตรวจสอบว่ามี:
   - `https://openchat.sbs/api/auth/google/callback`
3. ในหน้าเว็บ `https://openchat.sbs/login` ให้กดปุ่ม **"เข้าสู่ระบบด้วย Google"** เพื่อทดสอบว่าล็อกอินได้จริง

### 3.4 ตรวจสอบ Scope Enforcement (บล็อกฟีเจอร์นอกขอบเขต)
- ทดสอบเข้า URL นอกขอบเขต เช่น:
  - `https://openchat.sbs/signup`
  - `https://openchat.sbs/admin/super`
- ทุกเส้นทางนอกขอบเขตต้องแสดงผลเป็น **404 Not Found**

---

## 4. แผนย้อนกลับฉุกเฉิน (Rollback Plan)

หากพบปัญหาใดๆ และต้องการสลับกลับไปยังโปรเจกต์หลักเดิมในทันที:

1. **หยุดโปรเจกต์ใหม่:**
   - กด `Ctrl + C` ในหน้าต่างที่รัน `orgchat-ai-thesis`
2. **หากมีการแก้ไข `config.yml` ของ cloudflared:**
   - แก้กลับให้ชี้ไปยังพอร์ตเดิมของโปรเจกต์หลัก (5005)
3. **สตาร์ทโปรเจกต์หลักเดิม:**
   - ไปที่ `C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai` (หรือโฟลเดอร์เดิม)
   - รัน `Run_OrgChat_Supervised.bat`
4. **ตรวจสอบ:**
   - เรียก `https://openchat.sbs/health` เพื่อยืนยันว่าระบบหลักกลับมาทำงานตามปกติ
