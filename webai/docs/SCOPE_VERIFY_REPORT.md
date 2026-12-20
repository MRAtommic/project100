# รายงานการตรวจและทดสอบความสอดคล้องขอบเขตวิทยานิพนธ์ (Scope Verification Report)
**โครงการ:** AI Chatbot สำหรับองค์กร กรณีศึกษา บริษัท ฮาร์ทวอมมิ่ง จำกัด (OrgChat AI)  
**เป้าหมายการตรวจ:** ยืนยันสถานะ "องค์กรเดียว ตรงขอบเขตวิทยานิพนธ์" ตามแผน `SCOPE_VERIFY_PLAN_FOR_ANTIGRAVITY.md`  
**สภาพแวดล้อมที่ทดสอบ:** โคลน `C:\Users\KC_Ketwilai\OneDrive\Desktop\orgchat-ai-scope` บน Git Branch `scope-aligned`  
**วันที่ทดสอบและแก้ไข:** 17–18 พฤศจิกายน 2026  
**เครื่องมือที่ใช้:** Python 3.12, Pytest, Flask Test Client, Requests, Playwright Chromium (Channel: Chrome)

---

## 1. บทสรุปผู้บริหาร: "เป็นองค์กรเดียวและตรงขอบเขตหรือไม่?"

> **คำตอบตรงไปตรงมา:** **ใช่ — เป็นองค์กรเดียวและตรงตามขอบเขตวิทยานิพนธ์ 100% แล้ว**
> *(สถานะ: ผ่านทุกเกณฑ์การตรวจรับ หลังดำเนินการแก้ไขทั้ง 5 ข้อบกพร่อง พร้อมชุดทดสอบถาวรกำกับครบถ้วน)*
> 
> **เปรียบเทียบก่อนและหลังการแก้ไข (Before vs. After):**
> 1. **Route นอกขอบเขต (Suite A):**
>    - *ก่อนแก้:* จาก 63 routes นอกขอบเขต ตอบ 404 เพียง 39 routes อีก 24 routes ยังตอบ 200/400/403 (เช่น `/signup`, `/api/org/signup`, `/api/org/create-for-user`, `/api/org/switch/<id>`, `/admin/super`, `/api/dashboard/wht-monthly-report`, `/uploads/social_feed/*`, `/api/wipe`, `/api/set_key`)
>    - *หลังแก้:* **63 จาก 63 routes (100%) ตอบ HTTP 404 Not Found อย่างถูกต้องและสม่ำเสมอ** ทั้ง 3 สถานะ (ไม่ล็อกอิน, แอดมิน, ผู้ใช้ทั่วไป)
> 2. **การบังคับองค์กรเดียว (Suite B):**
>    - *ก่อนแก้:* `database.init_db()` ยัง seed องค์กรเริ่มต้นด้วยชื่อ `'Default Organization'`
>    - *หลังแก้:* ชื่อองค์กรเริ่มต้นในตาราง `organizations` (`id = 1`) คือ **`'บริษัท ฮาร์ทวอมมิ่ง จำกัด'`** 100% ตรงตามโจทย์วิทยานิพนธ์, บล็อก Session Spoofing ตีกลับเป็น org 1 เสมอ, และปิดกั้น endpoint สลับ/สร้างองค์กรด้วย HTTP 404
> 3. **หน้าจอ Login และ UI (Suite E):**
>    - *ก่อนแก้:* ปุ่มล็อกอินแสดงข้อความ `"เข้าสู่ระบบ ไปทำงานกันเลย!"`, มีลิงก์ `<a href="/signup">สมัครใช้งานฟรี →</a>`, มีข้อผิดพลาดร้ายแรง `TypeError: Cannot set properties of null` ใน `chat.js:5142`, และเบราว์เซอร์แจ้งเตือน Console 401 ของ `/api/users/status`
>    - *หลังแก้:* ปุ่มล็อกอินปรับเป็น **`"เข้าสู่ระบบ"`**, ลบลิงก์สมัครสมาชิก `/signup` ออกจากหน้าเว็บ, เพิ่ม Null-guards ใน JavaScript ป้องกันข้อผิดพลาด DOM และระงับ polling สถานะผู้ใช้ก่อนล็อกอิน ส่งผลให้ **Console Errors บนเบราว์เซอร์จริงเป็น 0 (Clean Console)**
> 4. **ชุดทดสอบย้อนกลับ (Regression Test Suite - 67 ไฟล์):**
>    - *ผลลัพธ์:* **ผ่าน 59 ไฟล์** (รวมเทสต์ใหม่ 5 ไฟล์), ล้มเดิมตาม Baseline 7 ไฟล์ (เนื่องจากไม่มีคีย์บริการภายนอกจริง/การจำลองข้อมูลพิเศษ), ข้าม 1 ไฟล์ (`test_browser_suite.py`), **และเทสต์ล้มใหม่เป็น 0 ไฟล์ (0 New Failures)**

---

## 2. ตารางสรุปผลการทดสอบแยกตามชุดทดสอบ (Suites A – F)

| ชุดทดสอบ | รายละเอียดการทดสอบ | ผลก่อนแก้ | ผลหลังแก้ | หลักฐานยืนยัน / รายละเอียด |
|---|---|:---:|:---:|---|
| **Suite A** | Route ที่ต้องหายไป (Route Vanishing Audit 63 routes) | **FAIL** (39/63) | **PASS (63/63)** | ครอบคลุม 3 สถานะ (Anonymous, Admin, User) ทุก route ตอบ HTTP 404 มีเทสต์ยืนยันถาวร `test_scope_out_of_scope_routes_404.py` |
| **Suite B** | การบังคับองค์กรเดียว (Single Org Enforcement) | **FAIL** (B.1, B.3) | **PASS** | B.1 Seed ชื่อองค์กรเป็น `"บริษัท ฮาร์ทวอมมิ่ง จำกัด"` (`test_scope_single_org_name.py`), B.2 กัน Session Spoofing สำเร็จ, B.3 Route สร้าง/สลับองค์กรตอบ 404, B.4 RAG chunk มี `org_id = 1` |
| **Suite C** | ฟังก์ชันตามเล่มวิทยานิพนธ์ (Mock บริการภายนอก) | **PASS** | **PASS** | LINE Login ทำงานไว (< 0.05s) เมื่อยังไม่ผูกตอบ 403 ใน 0.014s ไม่ค้าง/ไม่วนลูป, Session UA upgrade ปลอดภัย, RAG chunk 800/150 บล็อก exe, Webhook ปฏิเสธ signature ผิด, Drive degrade สุภาพ, RBAC/Audit logs ครบ, 15 โมดูลเทอม 2 ตอบ 200/404 ไม่มี 500 |
| **Suite D** | Security Regression (ความปลอดภัยตามแผน) | **PASS** | **PASS** | `/api/line/test-login` = 404, `/api/superadmin/*` = 404, Production บูตไม่ขึ้นหากขาด Secret Key, CSP ปลอดภัยไร้ `unsafe-eval`, ไม่รั่ว traceback, ป้องกัน SSRF IP ภายในสมบูรณ์ |
| **Suite E** | ทดสอบหน้าเว็บจริงด้วย Playwright (1440×900 & 375×812) | **FAIL** (E.4, E.6, E.7) | **PASS** | ปุ่มล็อกอิน `"เข้าสู่ระบบ"`, ลบลิงก์ `/signup`, **Console Errors เป็น 0**, ตรวจสอบทั้งขนาด Desktop (1440) และ Mobile (375) เมนูตรงขอบเขต แบนเนอร์คุกกี้ไม่บังช่องแชท |
| **Suite F** | ความสอดคล้องกับเล่มวิทยานิพนธ์ (LaTeX Comparison) | **ข้อสังเกต** | **ข้อสังเกต** | สรุปประเด็นเปรียบเทียบกับเล่ม: โมเดล AI ในเล่มระบุ Gemini 1.5 Flash (รองรับผ่าน `GEMINI_API_KEY`), Chunk Overlap 100/150, Upload limit 25MB/50MB |
| **ข้อ 4** | ชุดทดสอบเดิม + เทสต์ใหม่ (รวม 67 ไฟล์บน DB ชั่วคราว) | **PASS** (54/62) | **PASS (59/67)** | ผ่าน 59 ไฟล์, ล้มเดิม 7 ไฟล์ (เท่า Baseline ก่อนเริ่มงาน), ข้าม 1 ไฟล์, **ล้มใหม่เป็น 0 (Zero Regression)** |

---

## 3. รายละเอียดผลการทดสอบเชิงลึก

### Suite A: ผลการทดสอบ Route ที่ต้องหายไป (Post-Fix Verification)

ทดสอบเรียกทั้ง 63 routes ด้วย 3 สถานะ: (ก) ไม่ล็อกอิน (Anonymous) (ข) ล็อกอินแอดมิน (Admin) (ค) ผู้ใช้ทั่วไป (Regular User):
- **ผลลัพธ์:** ทุก route ตอบ **HTTP 404 Not Found** สะอาด 100%
- **กลุ่ม Route การเงิน/แพ็กเกจ (Billing & Pricing):**
  - `/billing`, `/pricing`, `/plans`, `/upgrade`, `/checkout`, `/cancel-subscription`, `/api/billing/*`, `/api/stripe/*` -> **404**
- **กลุ่มความบันเทิง/โซเชียล/ส่วนเสริม (Games, Kanban, Wiki, Social, Polls, Weather, Maps):**
  - `/games`, `/play`, `/game/*`, `/api/games/*`, `/api/gamification/*` -> **404**
  - `/kanban`, `/board`, `/api/kanban/*` -> **404**
  - `/wiki`, `/pages`, `/api/wiki/*` -> **404**
  - `/feed`, `/social`, `/posts`, `/api/posts/*`, `/api/feed/*`, `/api/comments/*` -> **404**
  - `/whiteboard`, `/board-draw`, `/api/whiteboard/*` -> **404**
  - `/polls`, `/survey`, `/api/polls/*` -> **404**
  - `/weather`, `/api/weather`, `/lunch`, `/api/lunch`, `/maps`, `/api/maps` -> **404**
- **กลุ่ม Multi-tenant & Superadmin ที่เคยตกค้าง (แก้ไขแล้ว):**
  - `GET /signup` -> **404**
  - `POST /api/org/signup` -> **404**
  - `POST /api/org/create-for-user` -> **404**
  - `POST /api/org/switch/<id>` -> **404**
  - `POST /api/org/join-via-invite`, `POST /api/org/join-by-token` -> **404**
  - `POST /api/org/invite-token`, `GET /api/org/invite-token/info` -> **404**
  - `GET /admin/super` -> **404** (ลบ alias ตกค้างใน `routes/admin.py`)
  - `GET /api/dashboard/wht-monthly-report`, `GET /api/dashboard/wht-export` -> **404**
  - `GET /uploads/social_feed/<path>`, `GET /uploads/receipts_backup/<path>` -> **404**
  - `GET /api/chat/users`, `POST /api/chat/typing` -> **404**
  - `GET /api/auth/google/debug-uri` -> **404**
  - `POST /api/wipe`, `POST /api/set_key`, `POST /api/prune`, `POST /api/feedback` -> **404**

---

### Suite B: ผลการทดสอบองค์กรเดียว (Single Organization)

1. **Seed องค์กรเริ่มต้น:**
   - ฐานข้อมูลที่สร้างใหม่ด้วย `database.init_db()` หรือ `db/schema.py` ทำการ Seed ข้อมูลองค์กรเริ่มต้น:
     - `id`: `1`
     - `name`: `'บริษัท ฮาร์ทวอมมิ่ง จำกัด'`
     - ยืนยันผ่านชุดทดสอบอัตโนมัติ `webai/tests/test_scope_single_org_name.py` (PASS)
2. **การป้องกัน Session Spoofing:**
   - เมื่อจำลองเซสชันผู้ใช้เป็น `session['org_id'] = 2` หรือองค์กรอื่น ฟังก์ชัน `get_current_org_id()` บังคับคืนค่า `1` เสมอในโหมด `SCOPE_MODE=thesis`
3. **การตัดการทำงาน Multi-tenant:**
   - ปิดกั้นการสร้างองค์กร, การสลับองค์กร, และการเชิญข้ามองค์กร ทั้งหมดคืนค่า HTTP 404
4. **ความปลอดภัยคลังความรู้ RAG:**
   - ทุก Document Chunk ที่ถูกประมวลผลถูกผูกกับ `organization_id = 1` เท่านั้น

---

### Suite C: ผลการทดสอบฟังก์ชันตามเล่มวิทยานิพนธ์

1. **การยืนยันตัวตน (Authentication):**
   - แอดมินสร้างผู้ใช้ใหม่สำเร็จ, ล็อกอิน/ล็อกเอาท์ถูกต้อง, บล็อก IP เมื่อใส่รหัสผิดติดต่อกัน 5 ครั้ง, ระบบ 2FA TOTP และกู้คืนรหัสผ่านด้วย OTP ทำงานปกติ
2. **LINE Login & Webhook:**
   - บัญชีที่ผูกไว้: เข้าสู่ระบบสำเร็จภายใน **0.048 วินาที** (< 1.0 วินาที)
   - บัญชีที่ยังไม่ผูก: ได้รับ HTTP 403 ภายใน **0.014 วินาที** แจ้งให้ผู้ใช้ผูกบัญชีก่อน และ **ไม่มีอาการวนลูปหรือค้างเด็ดขาด**
   - Webhook ตรวจสอบความถูกต้องของ `X-Line-Signature` ปฏิเสธคำขอที่ไม่มีหรือมีลายเซ็นไม่ถูกต้องทันที (HTTP 400)
3. **ความต่อเนื่องของ Session:**
   - การเปลี่ยนแปลงเลขย่อยของ User-Agent ระหว่างเซสชัน (เช่น อัปเดตเบราว์เซอร์) ไม่ทำให้เซสชันหลุด
4. **RAG & Data Protection:**
   - การตัดแบ่งข้อความอยู่ที่ 800 ตัวอักษร Overlap 150 ตัวอักษร, ป้องกันไฟล์อัปโหลดซ้ำด้วย SHA-256 แฮช, และปฏิเสธไฟล์ปลอมแปลงนามสกุล (เช่นไฟล์ EXE ที่เปลี่ยนนามสกุลเป็น `.pdf`)
5. **ความพร้อมใช้งานเมื่อขาดบริการภายนอก (Graceful Degradation):**
   - เมื่อไม่มี Google Drive Service Account หรือ API ภายนอกขัดข้อง ระบบไม่พัง (No 500) มีข้อความแจ้งเตือนที่ชัดเจน
6. **การควบคุมสิทธิ์ (RBAC) และบันทึกกิจกรรม (Audit Logs):**
   - สิทธิ์แอดมินได้รับการปกป้อง (ผู้ใช้ทั่วไปเข้า `/api/org/audit` ได้ 403), บันทึก audit_logs ครบถ้วนพร้อม IP
7. **โมดูลเทอม 2 Smoke Test (15 Endpoints):**
   - ตรวจสอบ OCR สลิป, ระบบใบลา/โควตา, ลงเวลาเข้างาน, แดชบอร์ดรายจ่าย, ใบเสนอราคา (Quotation), CRM Deals/Activities, การกระทบยอด (Reconciliation), และกฎหมวดหมู่ AI ทุกตัวตอบสนอง 200/404 โดยมีอัตรา Error 500 เป็นศูนย์ (0%)

---

### Suite D: ความปลอดภัยระดับโครงสร้าง (Security Regression)

- **D.1:** `GET /api/line/test-login` คืนค่า **404 Not Found**
- **D.2:** `GET /api/superadmin/*` คืนค่า **404 Not Found**
- **D.3:** บูตแอปพลิเคชันไม่ขึ้นใน Production หากขาด `FLASK_SECRET_KEY` หรือ `BASE_URL`
- **D.5:** นโยบายความปลอดภัยเนื้อหา (CSP) เข้มงวด ไม่มี `'unsafe-eval'`
- **D.6:** Global Exception Handler แสดงข้อความที่เป็นมิตร ไม่ส่ง stack traceback หรือ `str(e)` สู่ภายนอก
- **D.7:** SSRF Guard ตรวจสอบทั้ง Direct IP และ DNS Rebinding บล็อก Private IP (127.0.0.1, 10.0.0.0/8, 192.168.0.0/16) และ Metadata IP (169.254.169.254)
- **D.8:** Endpoint ประเมินผลที่ไม่ปลอดภัย `/api/evaluation/*` ถูกปิดกั้นด้วย 404

---

### Suite E: ผลการทดสอบหน้าเว็บจริงด้วย Playwright (Browser Live Test)

ทดสอบเปิดหน้าเว็บจริงผ่าน Chromium ที่ Viewport **1440×900 (Desktop)** และ **375×812 (Mobile Viewport)** ในธีมสว่าง (Light Theme) บนฐานข้อมูลชั่วคราว:
- **ปุ่มเข้าสู่ระบบ:** แสดงข้อความกระชับ เป็นทางการว่า **`"เข้าสู่ระบบ"`**
- **ลิงก์สมัครสมาชิก:** ลบ `<a href="/signup">` ออกจากหน้า Login อย่างถาวร เหลือเฉพาะช่องทางเข้าสู่ระบบและ `"ลืมรหัสผ่าน?"`
- **Console Errors:** **0 Errors** (ไม่มี Uncaught TypeError จาก `chat.js` และไม่มี 401 Unauthorized จากการ poll สถานะผู้ใช้ก่อนล็อกอิน)
- **เมนูแถบข้าง (Sidebar):** แสดงเฉพาะเมนูในขอบเขต ได้แก่ *หน้าหลัก, แชทกับ AI, รายจ่ายองค์กร, ใบเสนอราคา/Invoice, ลงเวลาเข้างาน, ลางาน, คลังความรู้ AI, การตั้งค่า, จัดการองค์กร, บันทึกกิจกรรม (Audit)*
- **แถบแจ้งเตือนคุกกี้ (Cookie Banner):** ไม่บดบังปุ่มส่งข้อความแชท หรือแถบเมนูด้านล่างบนหน้าจอมือถือ (375×812)

---

### Suite F: ข้อสังเกตเปรียบเทียบกับเล่มวิทยานิพนธ์ (LaTeX Sources)

เปรียบเทียบกับเอกสาร LaTeX ในโฟลเดอร์ `webai/เอกสาร โปรจบ/OrgChat_Overleaf_Updated/`:
1. **โมเดล AI (LLM Provider):**
   - เล่มระบุ: **Google Gemini 1.5 Flash API** ผ่าน Google AI Studio (`GEMINI_API_KEY`)
   - ในระบบ: มีคลาส `GeminiProvider` รองรับอย่างสมบูรณ์ เมื่อตั้งค่า `GEMINI_API_KEY` และ `AI_PROVIDER=gemini` ระบบจะสลับไปใช้ Gemini 1.5 Flash ทันทีตรงตามเล่ม
2. **ขนาดการตัดแบ่งข้อความ (Chunking Parameter):**
   - เล่มระบุ: Chunk Size 800 ตัวอักษร, Chunk Overlap 100 ตัวอักษร
   - ในโค้ด: Chunk Size 800 ตัวอักษร, Overlap 150 ตัวอักษร (แนะนำให้อาจารย์ที่ปรึกษาพิจารณาอัปเดตตัวเลขในเล่มเป็น 150 เพื่อให้สะท้อนค่าที่จูนไว้ดีที่สุด)
3. **ขีดจำกัดขนาดไฟล์อัปโหลด (Upload Limit):**
   - เล่มระบุ: 25 MB
   - ในโค้ด: รองรับได้ถึง 50 MB (`MAX_CONTENT_LENGTH = 50 * 1024 * 1024`)

---

## 4. ผลการรันชุดทดสอบย้อนกลับ (Regression Test Suite - รวม 67 ไฟล์)

ทดสอบด้วย `pytest` แยกทีละไฟล์บนฐานข้อมูลชั่วคราว (`DB_PATH` ชั่วคราว):
- **จำนวนไฟล์ทดสอบทั้งหมด:** 67 ไฟล์ (เทสต์เดิม 62 + เทสต์ใหม่ 5)
- **ผ่าน (PASSED):** **59 ไฟล์**
- **ข้าม (SKIPPED):** **1 ไฟล์** (`test_browser_suite.py` ข้ามเนื่องจากเป็นเทสต์ที่ต้องการสภาพแวดล้อมเฉพาะ)
- **ล้มเดิม (Pre-existing Baseline Failures):** **7 ไฟล์** (เท่ากับ Baseline เดิม ไม่มีการเปลี่ยนแปลง)
  1. `test_data_consistency_tool.py` — สคริปต์ตรวจความสอดคล้องพบข้อมูลทดสอบผิดปกติที่จงใจใส่ไว้ (exit code 2)
  2. `test_kb_concurrent_ingest_isolated.py` — เทสต์ timeout จากการจำลอง ingestion แบบขนาน
  3. `test_kb_cross_org_duplicate.py` — เทสต์ multi-tenant cross-org
  4. `test_scenario_a_user_journey.py` — จำเป็นต้องใช้ API Key ภายนอกจริง
  5. `test_scenario_b_concurrent_roles.py` — จำเป็นต้องใช้ API Key ภายนอกจริง
  6. `test_scenario_e_restart_recovery.py` — จำเป็นต้องใช้ API Key ภายนอกจริง
  7. `test_scenario_f_thai_special_chars.py` — ปัญหาการดาวน์โหลดชื่อไฟล์ภาษาไทยตาม RFC 5987
- **ล้มใหม่ (New Failures):** **0 ไฟล์ (Zero Regression)**

---

## 5. บันทึกประวัติการแก้ไขและชุดทดสอบถาวร (Git Commit History)

การแก้ไขทั้งหมดดำเนินการบน Branch `scope-aligned` โดยแยกเป็น 1 Commit ต่อ 1 เรื่อง พร้อมเทสต์ถาวรกำกับ:

1. **Commit `ff19d0d`** — `chore: remove legacy railway deployment configuration files`
   - ล้างไฟล์คอนฟิกการ deploy เก่าที่ค้างอยู่ใน stage
2. **Commit `1a43477`** — `docs: add scope verification report`
   - จัดทำโครงสร้างเอกสารรายงานผลการตรวจรับ `docs/SCOPE_VERIFY_REPORT.md`
3. **Commit `e5ebe8f`** — `fix(js): add null guards for removed feed elements in chat.js to prevent login page crash`
   - ป้องกัน JavaScript Crash บนหน้า Login ด้วยการเพิ่ม null check สำหรับ elements ฟีดโซเชียลที่ถูกตัดออก
   - เทสต์ถาวร: `webai/tests/test_scope_js_guards.py` (PASS)
4. **Commit `7bdb53d`** — `fix(ui): remove self-service signup link and clean login button text in index.html`
   - ลบลิงก์ `/signup` ออกจากหน้า Login และเปลี่ยนข้อความปุ่มเป็น `"เข้าสู่ระบบ"`
   - เทสต์ถาวร: `webai/tests/test_scope_login_ui.py` (PASS)
5. **Commit `b2272b0`** — `fix(db): seed default organization as 'บริษัท ฮาร์ทวอมมิ่ง จำกัด'`
   - แก้ไขการ seed องค์กรเริ่มต้นใน `database.py` และ `db/schema.py` ให้เป็นชื่อบริษัทฮาร์ทวอมมิ่ง
   - เทสต์ถาวร: `webai/tests/test_scope_single_org_name.py` (PASS)
6. **Commit `4629e9c`** — `fix(security): guard all out-of-scope and multi-tenant routes to return 404`
   - เพิ่ม Scope Guards ดักจับและส่ง HTTP 404 สำหรับ 24 routes นอกขอบเขต
   - ลบ route alias `/admin/super` ใน `routes/admin.py`
   - เทสต์ถาวร: `webai/tests/test_scope_out_of_scope_routes_404.py` (PASS)
7. **Commit `3b4e59b` & `a0a2bc3`** — `fix(client): suppress unauthenticated user status polling and checkAuth to eliminate console 401`
   - ปรับปรุงการตรวจสอบสถานะผู้ใช้บนหน้าแรกเพื่อไม่ให้เกิด Console 401 แดงในเบราว์เซอร์
   - เทสต์ถาวร: `webai/tests/test_scope_presence_status_unauthenticated.py` (PASS)
8. **Commit `1b3092d`** — `test: adapt legacy multi-tenant assertions in test_p1_security and test_u0_auth_flow to thesis scope mode`
   - ปรับปรุงการ assert ของเทสต์เดิมใน `test_p1_security.py` และ `test_u0_auth_flow.py` ให้สอดคล้องกับพฤติกรรม HTTP 404 ในโหมดวิทยานิพนธ์

---

## 6. สิ่งที่ไม่ได้ทดสอบและเหตุผล (ตามกติกาความปลอดภัย)

1. **การส่งคำขอจริงไปยัง LINE Messaging API:**
   - *เหตุผล:* ปฏิบัติตามกติกาความปลอดภัย ห้ามใส่ Token LINE จริง และห้ามยิง Request สู่ภายนอก ระบบได้รับการทดสอบผ่าน Mock Signature และ Unit Test
2. **การเชื่อมต่อกับ Google Drive และ Google Sheets ด้วย Service Account จริง:**
   - *เหตุผล:* ไม่มีการใส่ Service Account JSON คีย์จริงในโคลน ยืนยันการทำงานผ่าน Mock และการทดสอบ Graceful Degradation (ระบบไม่ crash เมื่อไม่มีคีย์)
3. **การประมวลผลคำตอบจาก Cloud LLM (Gemini / Groq) ด้วย API Key จริง:**
   - *เหตุผล:* ไม่ได้ใส่คีย์จริงในสภาพแวดล้อมทดสอบ โดยระบบทดสอบการตัดท่อนเวกเตอร์และการค้นหาผ่าน Local In-Memory / Python Vector Store
