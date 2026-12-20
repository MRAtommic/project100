# SCOPE_MAP — แผนที่ขอบเขตระบบ OrgChat AI (ฉบับอิงปริญญานิพนธ์)

> **เอกสารอ้างอิง:** เล่มโครงงานพิเศษ บทที่ 1 (1.3 ขอบเขต) และบทที่ 3 (DFD, ER, Wireframe)
> **สถานะ:** สำรวจและจัดทำแผนที่ตามแผน `PLAN_SCOPE_ALIGNED_CLONE.md` ขั้นที่ 1 (ยังไม่มีการแก้ไขโค้ดแอปพลิเคชัน)

## สรุปภาพรวมการตัดสินใจ

| หมวดหมู่ | รวมทั้งหมด | เก็บ (Keep) | แก้ไข (Modify) | ลบ (Delete) | ถามเจ้าของ (Ask) |
|---|---|---|---|---|---|
| **1. Routes (เส้นทาง API)** | 460 | 274 | 61 | 112 | 13 |
| **2. Database Tables (ตารางข้อมูล)** | 78 | 39 | 10 | 25 | 4 |
| **3. Frontend Views (หน้าจอ SPA)** | 27 | 12 | 3 | 8 | 4 |
| **4. Frontend JS Files (ไฟล์สคริปต์)** | 19 | 11 | 6 | 2 | 0 |

---

## 1. Route Map (แผนที่เส้นทาง API ทั้งหมด)

| ลำดับ | ไฟล์ | Path | Method | ชื่อฟังก์ชัน | คำตัดสิน | เหตุผล / ขอบเขต |
|:---:|---|---|:---:|---|:---:|---|
| 1 | `routes/admin.py` | `/api/admin/line/settings` | `GET/POST` | `admin_line_settings` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 2 | `routes/admin.py` | `/api/admin/system-alerts` | `GET` | `get_system_alerts` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 3 | `routes/admin.py` | `/api/admin/dismiss-alert` | `POST` | `dismiss_system_alert` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 4 | `routes/admin.py` | `/api/admin/attendance` | `GET` | `get_admin_attendance` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 5 | `routes/admin.py` | `/api/admin/attendance/daily` | `GET` | `get_admin_attendance_daily` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 6 | `routes/admin.py` | `/api/admin/attendance/record` | `POST` | `save_admin_attendance_record` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 7 | `routes/admin.py` | `/api/admin/attendance/delete` | `POST` | `delete_admin_attendance_record` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 8 | `routes/admin.py` | `/api/admin/attendance/export-csv` | `GET` | `export_admin_attendance_csv` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 9 | `routes/admin.py` | `/api/attendance/today` | `GET` | `get_attendance_today` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 10 | `routes/admin.py` | `/api/attendance/clock` | `POST` | `clock_attendance_web` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 11 | `routes/admin.py` | `/api/attendance/my-history` | `GET` | `get_my_attendance_history` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 12 | `routes/admin.py` | `/api/attendance/org-summary` | `GET` | `get_attendance_org_summary` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 13 | `routes/admin.py` | `/api/attendance/org-members-status` | `GET` | `get_attendance_org_members_status` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 14 | `routes/admin.py` | `/api/attendance/admin/manual-record` | `POST` | `post_attendance_admin_manual_record` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 15 | `routes/admin.py` | `/api/attendance/admin/record/<int:record_id>` | `DELETE` | `delete_attendance_admin_record` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 16 | `routes/admin.py` | `/api/org/line/channel-config` | `GET` | `get_org_line_channel_config` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 17 | `routes/admin.py` | `/api/org/line/channel-config` | `POST` | `save_org_line_channel_config` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 18 | `routes/admin.py` | `/api/org/line/channel-config/test` | `POST` | `test_org_line_channel_config` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 19 | `routes/admin.py` | `/api/org/line/channel-config` | `DELETE` | `delete_org_line_channel_config` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 20 | `routes/admin.py` | `/api/org/line/register-group` | `POST` | `register_line_group_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 21 | `routes/admin.py` | `/api/org/line/groups` | `GET` | `list_line_groups_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 22 | `routes/admin.py` | `/api/org/line/sync-group-names` | `POST` | `sync_line_group_names` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 23 | `routes/admin.py` | `/api/org/line/groups/<group_id>/toggle-bot` | `POST` | `toggle_line_group_bot_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 24 | `routes/admin.py` | `/api/org/line/groups/<group_id>` | `DELETE/PUT` | `update_or_delete_line_group_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 25 | `routes/admin.py` | `/admin/line-groups` | `GET` | `admin_line_groups_page` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 26 | `routes/admin.py` | `/api/admin/line/broadcast-history` | `GET` | `get_broadcast_history` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 27 | `routes/admin.py` | `/api/admin/line/broadcast` | `POST` | `api_line_broadcast` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 28 | `routes/admin.py` | `/billing` | `GET` | `billing_page` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 29 | `routes/admin.py` | `/api/billing/status` | `GET` | `billing_status` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 30 | `routes/admin.py` | `/plan` | `GET` | `plan_page` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 31 | `routes/admin.py` | `/api/admin/orgs` | `GET` | `admin_list_orgs` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 32 | `routes/admin.py` | `/api/admin/billing/set-plan` | `POST` | `admin_set_plan` | **ลบแล้ว (Group 6)** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 33 | `routes/admin.py` | `/api/billing/checkout` | `POST` | `billing_checkout` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 34 | `routes/admin.py` | `/api/b/c` | `POST` | `billing_checkout` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 35 | `routes/admin.py` | `/api/billing/checkout-promptpay` | `POST` | `billing_checkout_promptpay` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 36 | `routes/admin.py` | `/api/b/cp` | `POST` | `billing_checkout_promptpay` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 37 | `routes/admin.py` | `/api/billing/portal` | `POST` | `billing_portal` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 38 | `routes/admin.py` | `/api/b/p` | `POST` | `billing_portal` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 39 | `routes/admin.py` | `/api/billing/cancel-plan` | `POST` | `billing_cancel_plan` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 40 | `routes/admin.py` | `/api/billing/webhook` | `POST` | `stripe_webhook` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 41 | `routes/admin.py` | `/api/dashboard/ai-insight` | `POST` | `tax_expense_ai_insight` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 42 | `routes/admin.py` | `/api/dashboard/tax-expense-data` | `GET` | `tax_expense_data_api` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 43 | `routes/admin.py` | `/api/dashboard/wht-monthly-report` | `GET` | `wht_monthly_report_api` | **ลบแล้ว (Group 5)** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 44 | `routes/admin.py` | `/api/dashboard/wht-export` | `POST` | `wht_export_excel` | **ลบแล้ว (Group 5)** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 45 | `routes/admin.py` | `/api/set_key` | `POST` | `set_key` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 46 | `routes/admin.py` | `/api/admin/reconcile/local-scan` | `POST` | `api_admin_reconcile_local_scan` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 47 | `routes/admin.py` | `/api/reconciliation/process` | `POST` | `process_reconciliation` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 48 | `routes/admin.py` | `/api/reconciliation/download/<report_id>` | `GET` | `download_recon_report` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 49 | `routes/admin.py` | `/api/reconciliation/download-filtered` | `POST` | `download_filtered_recon` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 50 | `routes/admin.py` | `/api/reconciliation/move-row` | `POST` | `move_row_between_sheets_api` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 51 | `routes/admin.py` | `/api/schedules` | `GET/POST` | `manage_schedules` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 52 | `routes/admin.py` | `/api/schedules/<int:sid>` | `DELETE/PUT` | `manage_schedule_item` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 53 | `routes/admin.py` | `/api/schedules/<int:sid>/toggle` | `POST` | `toggle_schedule_route` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 54 | `routes/admin.py` | `/api/schedules/clear-past` | `DELETE` | `delete_past_schedules_route` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 55 | `routes/admin.py` | `/api/schedules/archive-past` | `POST` | `archive_past_schedules_route` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 56 | `routes/admin.py` | `/api/lunch/random` | `GET` | `lunch_random` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ route และ lunch randomizer card/modal แล้ว) |
| 57 | `routes/admin.py` | `/api/lunch/all` | `GET` | `lunch_all` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ route และ lunch randomizer card/modal แล้ว) |
| 58 | `routes/admin.py` | `/api/lunch/add` | `POST` | `lunch_add` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ route และ lunch randomizer card/modal แล้ว) |
| 59 | `routes/admin.py` | `/api/lunch/delete/<int:place_id>` | `DELETE` | `lunch_delete` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ route และ lunch randomizer card/modal แล้ว) |
| 60 | `routes/admin.py` | `/api/admin/dashboard/stats` | `GET` | `admin_dashboard_stats` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 61 | `routes/admin.py` | `/api/admin/system/diagnostics` | `GET` | `admin_system_diagnostics` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 62 | `routes/admin.py` | `/api/admin/personas` | `GET` | `admin_get_personas` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 63 | `routes/admin.py` | `/api/admin/personas` | `POST` | `admin_create_persona` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 64 | `routes/admin.py` | `/api/admin/personas/<int:pid>` | `PUT` | `admin_update_persona` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 65 | `routes/admin.py` | `/api/admin/personas/<int:pid>` | `DELETE` | `admin_delete_persona` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 66 | `routes/admin.py` | `/api/admin/logs` | `GET` | `admin_get_logs` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 67 | `routes/admin.py` | `/api/admin/settings` | `GET/POST` | `admin_settings_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 68 | `routes/admin.py` | `/api/admin/users` | `GET` | `admin_list_users` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 69 | `routes/admin.py` | `/api/users/list` | `GET` | `list_users_for_sharing` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 70 | `routes/admin.py` | `/api/admin/users` | `POST` | `admin_create_user_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 71 | `routes/admin.py` | `/api/admin/users/<username>` | `PUT` | `admin_update_user_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 72 | `routes/admin.py` | `/api/admin/users/<username>/reset-password` | `POST` | `admin_reset_password_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 73 | `routes/admin.py` | `/api/admin/users/<username>` | `DELETE` | `admin_delete_user_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 74 | `routes/admin.py` | `/api/admin/users/<username>/unbind-line` | `POST` | `admin_unbind_user_line_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 75 | `routes/admin.py` | `/api/org/members` | `POST` | `invite_org_member` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 76 | `routes/admin.py` | `/api/admin/analytics` | `GET` | `get_admin_analytics` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 77 | `routes/admin.py` | `/api/schedules/<int:sched_id>/status` | `PATCH` | `patch_schedule_status` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 78 | `routes/admin.py` | `/api/schedules/reminders` | `GET` | `check_reminders` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (เล่มระบุเฉพาะกำหนดการบนหน้าหลัก ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 79 | `routes/admin.py` | `/api/leave/request` | `POST` | `api_leave_request` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 80 | `routes/admin.py` | `/api/leave/my` | `GET` | `api_leave_my` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 81 | `routes/admin.py` | `/api/admin/leave/all` | `GET` | `api_admin_leave_all` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 82 | `routes/admin.py` | `/api/leave/team-calendar` | `GET` | `api_leave_team_calendar` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 83 | `routes/admin.py` | `/api/admin/leave/status` | `POST` | `api_admin_leave_status` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 84 | `routes/admin.py` | `/api/admin/leave/batch-status` | `POST` | `api_admin_leave_batch_status` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 85 | `routes/admin.py` | `/api/leave/balance` | `GET` | `api_leave_balance` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 86 | `routes/admin.py` | `/api/admin/leave/balances` | `GET` | `api_admin_leave_balances` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 87 | `routes/admin.py` | `/api/admin/leave/quota/update` | `POST` | `api_admin_leave_quota_update` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 88 | `routes/admin.py` | `/api/leave/comment` | `POST` | `api_leave_add_comment` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 89 | `routes/admin.py` | `/api/admin/briefing/trigger` | `POST` | `api_admin_trigger_briefing` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 90 | `routes/admin.py` | `/api/leave/comments/<int:leave_id>` | `GET` | `api_leave_get_comments` | **เก็บ** | อยู่ในขอบเขต S5.2, S5.3: ระบบการลาและลงเวลาเข้า-ออกงาน |
| 91 | `routes/admin.py` | `/api/admin/notifications/clear_all` | `POST` | `admin_clear_all_notifications_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 92 | `routes/admin.py` | `/api/admin/chat/overview` | `GET` | `admin_chat_overview` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 93 | `routes/admin.py` | `/api/admin/chat/ai` | `GET` | `admin_ai_messages` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 94 | `routes/admin.py` | `/api/admin/chat/ai/delete/<int:mid>` | `DELETE/POST` | `admin_delete_ai_msg` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 95 | `routes/admin.py` | `/api/admin/chat/ai/clear` | `POST` | `admin_clear_ai` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 96 | `routes/admin.py` | `/api/admin/chat/room/<int:room_id>` | `GET` | `admin_room_messages` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 97 | `routes/admin.py` | `/api/admin/chat/room/delete/<int:mid>` | `DELETE/POST` | `admin_delete_room_msg` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 98 | `routes/admin.py` | `/api/admin/chat/room/<int:room_id>/clear` | `POST` | `admin_clear_room` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 99 | `routes/admin.py` | `/api/admin/chat/dm` | `GET` | `admin_dm_messages` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 100 | `routes/admin.py` | `/api/admin/chat/dm/delete/<int:mid>` | `DELETE/POST` | `admin_delete_dm_msg` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 101 | `routes/admin.py` | `/api/admin/chat/dm/clear` | `POST` | `admin_clear_dm_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 102 | `routes/admin.py` | `/api/admin/users/<username>/toggle-active` | `POST` | `admin_toggle_active_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 103 | `routes/admin.py` | `/api/admin/settings` | `GET` | `get_admin_settings` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 104 | `routes/admin.py` | `/api/admin/settings` | `POST` | `update_admin_settings` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 105 | `routes/admin.py` | `/admin/super` | `GET` | `superadmin_page` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 106 | `routes/admin.py` | `/superadmin` | `GET` | `superadmin_page` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 107 | `routes/admin.py` | `/api/superadmin/overview` | `GET` | `superadmin_overview` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 108 | `routes/admin.py` | `/api/superadmin/orgs` | `GET` | `superadmin_orgs` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 109 | `routes/admin.py` | `/api/superadmin/org/<int:org_id>/members` | `GET` | `superadmin_org_members` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 110 | `routes/admin.py` | `/api/superadmin/org/<int:org_id>/set-plan` | `POST` | `superadmin_set_plan` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 111 | `routes/admin.py` | `/api/superadmin/org/<int:org_id>` | `DELETE/POST` | `superadmin_delete_org` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 112 | `routes/admin.py` | `/api/superadmin/org/<int:org_id>/delete` | `DELETE/POST` | `superadmin_delete_org` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 113 | `routes/admin.py` | `/api/superadmin/users` | `GET` | `superadmin_users` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 114 | `routes/admin.py` | `/api/superadmin/user/<username>/reset-password` | `POST` | `superadmin_reset_password` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 115 | `routes/admin.py` | `/api/superadmin/user/<username>/toggle-active` | `POST` | `superadmin_toggle_active` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 116 | `routes/admin.py` | `/api/superadmin/user/<username>/set-role` | `POST` | `superadmin_set_role` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 117 | `routes/admin.py` | `/api/superadmin/user/<username>` | `DELETE/POST` | `superadmin_delete_user` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 118 | `routes/admin.py` | `/api/superadmin/user/<username>/delete` | `DELETE/POST` | `superadmin_delete_user` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 119 | `routes/admin.py` | `/api/superadmin/user/<username>/notes` | `POST` | `superadmin_update_notes` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 120 | `routes/admin.py` | `/api/superadmin/system` | `GET` | `superadmin_system` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 121 | `routes/admin.py` | `/api/superadmin/logs` | `GET` | `superadmin_logs` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 122 | `routes/admin.py` | `/api/superadmin/org/create` | `POST` | `superadmin_create_org` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 123 | `routes/admin.py` | `/api/superadmin/user/create` | `POST` | `superadmin_create_user` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 124 | `routes/admin.py` | `/api/superadmin/billing` | `GET` | `superadmin_billing` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 125 | `routes/admin.py` | `/api/superadmin/broadcast` | `POST` | `superadmin_broadcast` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 126 | `routes/admin.py` | `/api/superadmin/broadcasts` | `GET` | `superadmin_broadcasts` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 127 | `routes/admin.py` | `/api/superadmin/system/clear-cache` | `POST` | `superadmin_clear_cache` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 128 | `routes/admin.py` | `/api/superadmin/system/kb-cleanup` | `POST` | `superadmin_kb_cleanup` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 129 | `routes/admin.py` | `/api/superadmin/system/backup` | `POST` | `superadmin_trigger_backup` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 130 | `routes/admin.py` | `/api/superadmin/system/backups` | `GET` | `superadmin_list_backups` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 131 | `routes/admin.py` | `/api/superadmin/system/scheduler` | `GET` | `superadmin_scheduler_status` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 132 | `routes/admin.py` | `/api/superadmin/system/send-expiry-reminders` | `POST` | `superadmin_send_expiry_reminders` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 133 | `routes/admin.py` | `/api/superadmin/system/health` | `GET` | `superadmin_health` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 134 | `routes/admin.py` | `/api/superadmin/impersonate/<username>` | `POST` | `superadmin_impersonate` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 135 | `routes/admin.py` | `/api/superadmin/exit-impersonate` | `POST` | `superadmin_exit_impersonate` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 136 | `routes/admin.py` | `/api/superadmin/broadcast-targeted` | `POST` | `superadmin_broadcast_targeted` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 137 | `routes/admin.py` | `/api/superadmin/db/tables` | `GET` | `superadmin_db_tables` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 138 | `routes/admin.py` | `/api/superadmin/db/table/<table_name>` | `GET` | `superadmin_db_table_data` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 139 | `routes/admin.py` | `/api/superadmin/db/table/<table_name>/row` | `POST` | `superadmin_db_table_insert` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 140 | `routes/admin.py` | `/api/superadmin/db/table/<table_name>/row/update` | `POST` | `superadmin_db_table_update` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 141 | `routes/admin.py` | `/api/superadmin/db/table/<table_name>/row/delete` | `POST` | `superadmin_db_table_delete` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 142 | `routes/admin.py` | `/api/superadmin/db/query` | `POST` | `superadmin_db_query` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 143 | `routes/admin.py` | `/edit_expense_form` | `GET/POST` | `edit_expense_form` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 144 | `routes/admin.py` | `/api/admin/db/backup` | `POST` | `api_admin_trigger_backup` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 145 | `routes/admin.py` | `/api/admin/db/backups` | `GET` | `api_admin_list_backups` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 146 | `routes/admin.py` | `/api/admin/whitelist` | `GET` | `api_admin_get_whitelist` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 147 | `routes/admin.py` | `/api/admin/whitelist/toggle` | `POST` | `api_admin_toggle_whitelist` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 148 | `routes/admin.py` | `/api/admin/whitelist` | `POST` | `api_admin_add_whitelist` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 149 | `routes/admin.py` | `/api/admin/whitelist/<email>` | `DELETE` | `api_admin_remove_whitelist` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 150 | `routes/admin.py` | `/api/dashboard/all-expenses` | `GET` | `api_dashboard_all_expenses` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 151 | `routes/admin.py` | `/api/dashboard/update-expense` | `POST` | `api_dashboard_update_expense` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 152 | `routes/admin.py` | `/api/dashboard/delete-expense` | `POST` | `api_dashboard_delete_expense` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 153 | `routes/admin.py` | `/api/peak/settings` | `GET` | `get_peak_settings` | **ลบแล้ว (Group 5)** | กรณี §3.3: ภาษีหัก ณ ที่จ่าย / PEAK / ใบแทนใบเสร็จ (เกินขอบเขต OCR->Sheets ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 154 | `routes/admin.py` | `/api/peak/settings` | `POST` | `save_peak_settings` | **ลบแล้ว (Group 5)** | กรณี §3.3: ภาษีหัก ณ ที่จ่าย / PEAK / ใบแทนใบเสร็จ (เกินขอบเขต OCR->Sheets ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 155 | `routes/admin.py` | `/api/reconciliation/fetch-peak` | `GET` | `fetch_peak_for_reconciliation` | **ลบแล้ว (Group 5)** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 156 | `routes/admin.py` | `/api/admin/audit-logs` | `GET` | `get_audit_logs_endpoint` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 157 | `routes/admin.py` | `/api/admin/audit-logs/export` | `GET` | `export_audit_logs_csv` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 158 | `routes/admin.py` | `/api/admin/user-clearance` | `POST` | `set_user_clearance` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 159 | `routes/admin.py` | `/api/kb/category/access-level` | `POST` | `set_category_access_level` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 160 | `routes/admin.py` | `/api/dashboard/create-payment-voucher` | `POST` | `api_dashboard_create_payment_voucher` | **ลบแล้ว (Group 5)** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 161 | `routes/admin.py` | `/api/categories` | `GET/POST` | `api_custom_categories` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 162 | `routes/admin.py` | `/api/categories/<int:cat_id>` | `DELETE` | `api_delete_custom_category` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 163 | `routes/admin.py` | `/api/category-rules` | `GET/POST` | `api_ai_category_rules` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 164 | `routes/admin.py` | `/api/category-rules/<int:rule_id>` | `DELETE` | `api_delete_ai_category_rule` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 165 | `routes/admin.py` | `/api/admin/security/metrics` | `GET` | `api_admin_security_metrics` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 166 | `routes/admin.py` | `/api/admin/security/audit-logs` | `GET` | `api_admin_audit_logs` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 167 | `routes/admin.py` | `/api/admin/security/export-csv` | `GET` | `api_admin_security_export_csv` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 168 | `routes/admin.py` | `/api/sync/offline_queue` | `GET/POST` | `api_sync_offline_queue` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 169 | `routes/admin.py` | `/api/admin/db/optimize` | `POST` | `api_admin_trigger_optimize` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 170 | `routes/admin.py` | `/api/org/flex-settings` | `GET` | `api_get_org_flex_settings` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 171 | `routes/admin.py` | `/api/org/flex-settings` | `POST` | `api_save_org_flex_settings` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 172 | `routes/admin.py` | `/api/org/flex-settings/reset` | `POST` | `api_reset_org_flex_settings` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 173 | `routes/admin.py` | `/api/org/flex-settings/preview` | `POST` | `api_preview_org_flex_settings` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 174 | `routes/auth.py` | `/api/auth/google/debug-uri` | `GET` | `auth_google_debug_uri` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 175 | `routes/auth.py` | `/api/auth/google/start` | `GET` | `auth_google_start` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 176 | `routes/auth.py` | `/api/auth/google/callback` | `GET` | `auth_google_callback` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 177 | `routes/auth.py` | `/api/auth/google/status` | `GET` | `auth_google_status` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 178 | `routes/auth.py` | `/api/auth/google/disconnect` | `POST` | `auth_google_disconnect` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 179 | `routes/auth.py` | `/line/link_magic/google` | `POST` | `line_link_magic_google` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 180 | `routes/auth.py` | `/line/link_magic` | `GET/POST` | `line_link_magic` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 181 | `routes/auth.py` | `/api/login` | `POST` | `api_login` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 182 | `routes/auth.py` | `/api/2fa/status` | `GET` | `get_2fa_status` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 183 | `routes/auth.py` | `/api/2fa/setup` | `POST` | `setup_2fa` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 184 | `routes/auth.py` | `/api/2fa/send-email-otp` | `POST` | `send_2fa_email_otp_api` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 185 | `routes/auth.py` | `/api/2fa/enable` | `POST` | `enable_2fa` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 186 | `routes/auth.py` | `/api/2fa/disable` | `POST` | `disable_2fa` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 187 | `routes/auth.py` | `/api/2fa/verify` | `POST` | `verify_2fa` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 188 | `routes/auth.py` | `/api/qr/generate` | `POST` | `qr_generate` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 189 | `routes/auth.py` | `/api/qr/poll/<token>` | `GET` | `qr_poll` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 190 | `routes/auth.py` | `/api/qr/approve/<token>` | `POST` | `qr_approve` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 191 | `routes/auth.py` | `/qr-login/<token>` | `GET` | `qr_login_page` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 192 | `routes/auth.py` | `/api/login/google` | `POST` | `api_login_google` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 193 | `routes/auth.py` | `/api/logout` | `POST` | `api_logout` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 194 | `routes/auth.py` | `/api/me` | `GET` | `api_me` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 195 | `routes/auth.py` | `/forgot-password` | `GET` | `forgot_password_page` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 196 | `routes/auth.py` | `/reset-password/<token>` | `GET` | `reset_password_page` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 197 | `routes/auth.py` | `/api/auth/forgot-password` | `POST` | `api_forgot_password` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 198 | `routes/auth.py` | `/api/auth/verify-reset-otp` | `POST` | `api_verify_reset_otp` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 199 | `routes/auth.py` | `/api/auth/reset-password` | `POST` | `api_reset_password` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 200 | `routes/auth.py` | `/signup` | `GET` | `signup_page` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 201 | `routes/auth.py` | `/onboarding` | `GET` | `onboarding_page` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 202 | `routes/auth.py` | `/api/org/public-info` | `GET` | `org_public_info` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 203 | `routes/auth.py` | `/api/current_user` | `GET` | `get_current_user_api` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 204 | `routes/auth.py` | `/api/org/create-for-user` | `POST` | `create_org_for_user` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (ฟังก์ชันสร้าง/สลับองค์กร/คำเชิญข้ามองค์กรในระบบ Multi-tenant) |
| 205 | `routes/auth.py` | `/api/org/signup` | `POST` | `org_signup` | **ลบแล้ว (Group 7)** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 206 | `routes/auth.py` | `/api/org/me` | `GET` | `get_current_org` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 207 | `routes/auth.py` | `/api/org/switch/<int:target_org_id>` | `POST` | `switch_org` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (ฟังก์ชันสร้าง/สลับองค์กร/คำเชิญข้ามองค์กรในระบบ Multi-tenant) |
| 208 | `routes/auth.py` | `/api/org/members/<username>/role` | `POST` | `update_org_member_role` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 209 | `routes/auth.py` | `/api/org/members/<username>/manager` | `POST` | `update_org_member_manager_route` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 210 | `routes/auth.py` | `/api/org/invite` | `POST` | `invite_org_member` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 211 | `routes/auth.py` | `/api/org/invite-email` | `POST` | `invite_email_org_member` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 212 | `routes/auth.py` | `/api/org/join-via-invite` | `POST` | `join_via_invite` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 213 | `routes/auth.py` | `/api/org/members/<username>/permissions` | `PUT` | `update_org_member_permissions` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 214 | `routes/auth.py` | `/api/org/quota` | `GET` | `get_org_quota_route` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 215 | `routes/auth.py` | `/api/org/members/export-csv` | `GET` | `export_org_members_csv` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 216 | `routes/auth.py` | `/api/org/transfer-ownership` | `POST` | `transfer_org_ownership_route` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 217 | `routes/auth.py` | `/api/org/invite-token` | `POST` | `create_org_invite_token_route` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 218 | `routes/auth.py` | `/join-org` | `GET` | `join_org_page` | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: Multi-tenant / Superadmin เกินขอบเขตองค์กรเดียว) |
| 219 | `routes/auth.py` | `/api/org/invite-token/info` | `GET` | `get_invite_token_info_route` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 220 | `routes/auth.py` | `/api/org/join-by-token` | `POST` | `join_org_by_token_route` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 221 | `routes/auth.py` | `/api/org/members/<username>/reset-password` | `POST` | `org_member_reset_password` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 222 | `routes/auth.py` | `/api/org/members/<username>` | `DELETE` | `remove_org_member` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 223 | `routes/auth.py` | `/api/org/profile` | `GET` | `get_org_profile_api` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 224 | `routes/auth.py` | `/api/org/profile` | `POST` | `update_org_profile_api` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 225 | `routes/auth.py` | `/api/org/logs` | `GET` | `get_org_logs_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 226 | `routes/auth.py` | `/api/org/announcements` | `GET/POST` | `org_announcements_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 227 | `routes/auth.py` | `/api/org/announcements/<int:aid>` | `DELETE` | `delete_org_announcement_api` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 228 | `routes/auth.py` | `/api/profile` | `GET` | `get_my_profile` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 229 | `routes/auth.py` | `/api/profile/update` | `POST` | `update_my_profile` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 230 | `routes/auth.py` | `/api/profile/ui-prefs` | `GET/POST` | `profile_ui_prefs` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 231 | `routes/auth.py` | `/api/user/my-settings` | `GET` | `get_my_settings` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 232 | `routes/auth.py` | `/api/user/bind-google` | `POST` | `user_bind_google_route` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 233 | `routes/auth.py` | `/api/user/unbind-google` | `POST` | `user_unbind_google_route` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 234 | `routes/auth.py` | `/api/user/unbind-line` | `POST` | `user_unbind_line_route` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 235 | `routes/auth.py` | `/api/user/bind-line-direct` | `POST` | `user_bind_line_direct` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 236 | `routes/auth.py` | `/api/user/update-notes` | `POST` | `update_my_notes` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 237 | `routes/auth.py` | `/api/user/change-password` | `POST` | `change_my_password` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 238 | `routes/auth.py` | `/api/line/login-init` | `GET` | `line_login_init` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 239 | `routes/auth.py` | `/api/line/confirm-move` | `POST` | `line_confirm_move` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 240 | `routes/auth.py` | `/api/line/login-callback` | `GET` | `line_login_callback` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 241 | `routes/auth.py` | `/api/line/exchange-token` | `GET` | `line_exchange_token` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 242 | `routes/auth.py` | `/api/org/upload-logo` | `POST` | `upload_org_logo` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 243 | `routes/auth.py` | `/api/signature/process-background` | `POST` | `process_signature_background` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 244 | `routes/auth.py` | `/api/org/departments` | `GET` | `get_org_departments_route` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 245 | `routes/auth.py` | `/api/org/departments` | `POST` | `create_org_department_route` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 246 | `routes/auth.py` | `/api/org/departments/<int:dept_id>` | `PUT` | `update_org_department_route` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 247 | `routes/auth.py` | `/api/org/departments/<int:dept_id>` | `DELETE` | `delete_org_department_route` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 248 | `routes/chat.py` | `/api/tts` | `POST` | `text_to_speech_api` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 249 | `routes/chat.py` | `/api/search` | `GET` | `search` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 250 | `routes/chat.py` | `/api/history` | `GET` | `get_history` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 251 | `routes/chat.py` | `/api/history/clear` | `POST` | `clear_history` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 252 | `routes/chat.py` | `/api/stats` | `GET` | `stats_route` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 253 | `routes/chat.py` | `/api/dashboard/data` | `GET` | `dashboard_data` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 254 | `routes/chat.py` | `/api/dashboard/briefing` | `GET` | `dashboard_briefing` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 255 | `routes/chat.py` | `/api/summary/generate` | `POST` | `generate_global_summary` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 256 | `routes/chat.py` | `/api/summarize_data` | `POST` | `summarize_data` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 257 | `routes/chat.py` | `/api/export` | `GET` | `export_chat` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 258 | `routes/chat.py` | `/api/logs` | `GET` | `get_logs` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 259 | `routes/chat.py` | `/api/admin/system/cleanup` | `POST` | `trigger_system_cleanup` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 260 | `routes/chat.py` | `/api/users/status` | `GET` | `get_all_users_status` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 261 | `routes/chat.py` | `/api/notifications/subscribed` | `GET` | `push_subscribed` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 262 | `routes/chat.py` | `/api/notifications/subscribe` | `POST` | `subscribe_push` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 263 | `routes/chat.py` | `/api/chat/list` | `GET` | `get_chat_list` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 264 | `routes/chat.py` | `/api/chat/users` | `GET` | `get_chat_users` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 265 | `routes/chat.py` | `/api/groups/create` | `POST` | `create_new_group` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (แชททีม/กลุ่ม) |
| 266 | `routes/chat.py` | `/api/groups/<int:room_id>/members` | `POST` | `add_members_to_group` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (แชททีม/กลุ่ม) |
| 267 | `routes/chat.py` | `/api/groups/<int:gid>/profile` | `POST` | `update_group_profile_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (แชททีม/กลุ่ม) |
| 268 | `routes/chat.py` | `/api/groups/<int:gid>` | `DELETE` | `delete_group_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (แชททีม/กลุ่ม) |
| 269 | `routes/chat.py` | `/api/chat/rooms/<int:room_id>/members` | `GET` | `get_room_members` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 270 | `routes/chat.py` | `/api/groups/<int:room_id>/members/<username>` | `DELETE` | `remove_room_member_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (แชททีม/กลุ่ม) |
| 271 | `routes/chat.py` | `/api/chat/messages/<ctype>/<cid>` | `GET` | `get_chat_messages_route` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 272 | `routes/chat.py` | `/api/chat/send` | `POST` | `send_unified_message` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 273 | `routes/chat.py` | `/api/chat/read` | `POST` | `chat_mark_read` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 274 | `routes/chat.py` | `/api/chat/unread` | `GET` | `get_unread_counts_route` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 275 | `routes/chat.py` | `/api/chat/typing` | `GET` | `get_typing` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 276 | `routes/chat.py` | `/api/chat/translate` | `POST` | `translate_chat_message` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 277 | `routes/chat.py` | `/api/chat` | `POST` | `chat` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 278 | `routes/chat.py` | `/api/chat/typing` | `POST` | `chat_typing` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 279 | `routes/chat.py` | `/api/chat/rooms/pin/<int:mid>` | `POST` | `pin_room_message` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 280 | `routes/chat.py` | `/api/chat/pin/<ctype>/<int:mid>` | `POST` | `pin_chat_message` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 281 | `routes/chat.py` | `/api/chat/delete/<ctype>/<int:mid>` | `DELETE/POST` | `delete_chat_message` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 282 | `routes/chat.py` | `/api/chat/edit/<ctype>/<int:mid>` | `POST/PUT` | `edit_chat_message` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 283 | `routes/chat.py` | `/api/search/global` | `GET` | `global_search_route` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 284 | `routes/chat.py` | `/api/admin/search-insights` | `GET` | `search_insights_route` | **เก็บ** | อยู่ในขอบเขต S2.3: ถามตอบ AI บนเว็บ |
| 285 | `routes/chat.py` | `/api/webrtc/ice` | `GET` | `webrtc_ice_servers` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 286 | `routes/features.py` | `/api/quotations` | `GET` | `quotation_list` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 287 | `routes/features.py` | `/api/quotations` | `POST` | `quotation_create` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 288 | `routes/features.py` | `/api/quotations/<int:qid>` | `GET` | `quotation_get` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 289 | `routes/features.py` | `/api/quotations/<int:qid>` | `PUT` | `quotation_update` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 290 | `routes/features.py` | `/api/quotations/<int:qid>` | `DELETE` | `quotation_delete` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 291 | `routes/features.py` | `/api/quotations/<int:qid>/status` | `POST` | `quotation_status` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 292 | `routes/features.py` | `/api/quotations/<int:qid>/pdf` | `GET` | `quotation_pdf` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 293 | `routes/features.py` | `/api/crm/customers` | `GET` | `crm_customers_list` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 294 | `routes/features.py` | `/api/crm/customers` | `POST` | `crm_customers_create` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 295 | `routes/features.py` | `/api/crm/customers/<int:cid>` | `GET` | `crm_customers_get` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 296 | `routes/features.py` | `/api/crm/customers/<int:cid>` | `PUT` | `crm_customers_update` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 297 | `routes/features.py` | `/api/crm/customers/<int:cid>` | `DELETE` | `crm_customers_delete` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 298 | `routes/features.py` | `/api/crm/deals` | `GET` | `crm_deals_list` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 299 | `routes/features.py` | `/api/crm/deals` | `POST` | `crm_deals_create` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 300 | `routes/features.py` | `/api/crm/deals/<int:did>` | `PUT` | `crm_deals_update` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 301 | `routes/features.py` | `/api/crm/deals/<int:did>` | `DELETE` | `crm_deals_delete` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 302 | `routes/features.py` | `/api/crm/activities` | `POST` | `crm_activity_add` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 303 | `routes/features.py` | `/api/wht/summary` | `GET` | `wht_summary` | **ลบแล้ว (Group 5)** | กรณี §3.3: ภาษีหัก ณ ที่จ่าย / PEAK / ใบแทนใบเสร็จ (เกินขอบเขต OCR->Sheets ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 304 | `routes/features.py` | `/api/wht/pdf` | `POST` | `wht_pdf` | **ลบแล้ว (Group 5)** | กรณี §3.3: ภาษีหัก ณ ที่จ่าย / PEAK / ใบแทนใบเสร็จ (เกินขอบเขต OCR->Sheets ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 305 | `routes/features.py` | `/api/meetings` | `GET` | `meeting_list` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 306 | `routes/features.py` | `/api/meetings/<int:mid>` | `GET` | `meeting_get` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 307 | `routes/features.py` | `/api/meetings/<int:mid>` | `PUT` | `meeting_update` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 308 | `routes/features.py` | `/api/meetings/<int:mid>` | `DELETE` | `meeting_delete` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 309 | `routes/features.py` | `/api/meetings/upload` | `POST` | `meeting_upload` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 310 | `routes/features.py` | `/api/meetings/<int:mid>/save-to-wiki` | `POST` | `meeting_save_wiki` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 311 | `routes/features.py` | `/api/sheets/tabs` | `GET` | `get_sheets_tabs` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 312 | `routes/features.py` | `/api/sheets/data` | `GET` | `get_sheets_data` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 313 | `routes/features.py` | `/api/sheets/update-cell` | `POST` | `update_sheets_cell` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 314 | `routes/features.py` | `/api/sheets/add-row` | `POST` | `add_sheets_row` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 315 | `routes/features.py` | `/api/receipt-replacement/scan` | `POST` | `receipt_replacement_scan` | **ลบแล้ว (Group 5)** | กรณี §3.3: ภาษีหัก ณ ที่จ่าย / PEAK / ใบแทนใบเสร็จ (เกินขอบเขต OCR->Sheets ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 316 | `routes/features.py` | `/api/reply-assistant/generate` | `POST` | `reply_assistant_generate` | **ถามเจ้าของ** | กรณี §3.3: ผู้ช่วยตอบแชทลูกค้า (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| 317 | `routes/features.py` | `/api/browser-agent/execute` | `POST` | `browser_agent_execute` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 318 | `routes/file_upload.py` | `/api/upload` | `POST` | `upload` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 319 | `routes/file_upload.py` | `/api/files` | `GET` | `list_files` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 320 | `routes/file_upload.py` | `/api/files/<file_id>` | `DELETE` | `delete_file_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 321 | `routes/file_upload.py` | `/api/files/<file_id>/category` | `PUT` | `update_file_category_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 322 | `routes/file_upload.py` | `/api/files/<file_id>/rename` | `POST/PUT` | `rename_file_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 323 | `routes/file_upload.py` | `/api/files/<file_id>/reprocess` | `POST` | `reprocess_file_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 324 | `routes/file_upload.py` | `/api/files/download/<filename>` | `GET` | `download_file` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 325 | `routes/file_upload.py` | `/api/drive/contents` | `GET` | `get_drive_contents` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 326 | `routes/file_upload.py` | `/api/drive/rename` | `POST` | `rename_drive_file` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 327 | `routes/file_upload.py` | `/api/drive/delete` | `DELETE/POST` | `delete_drive_file` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 328 | `routes/file_upload.py` | `/api/google/folders` | `GET` | `get_google_folders` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 329 | `routes/file_upload.py` | `/api/drive/upload` | `POST` | `web_drive_upload` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 330 | `routes/knowledge.py` | `/api/kb/cleanup-stale` | `POST` | `cleanup_stale_kb` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 331 | `routes/knowledge.py` | `/api/kb/crawl-preview` | `POST` | `kb_crawl_preview` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 332 | `routes/knowledge.py` | `/api/kb/crawl-ingest` | `POST` | `kb_crawl_ingest` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 333 | `routes/knowledge.py` | `/api/kb/crawl-refresh` | `POST` | `kb_crawl_refresh` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 334 | `routes/knowledge.py` | `/api/departments` | `GET` | `list_all_departments` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 335 | `routes/knowledge.py` | `/api/kb/categories` | `GET` | `list_categories` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 336 | `routes/knowledge.py` | `/api/kb/categories` | `POST` | `add_kb_category` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 337 | `routes/knowledge.py` | `/api/kb/categories/settings` | `POST` | `update_kb_category_settings` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 338 | `routes/knowledge.py` | `/api/kb/categories/<int:cat_id>` | `DELETE` | `delete_kb_category` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 339 | `routes/knowledge.py` | `/api/kb/categories/access/<int:cat_id>` | `GET` | `get_kb_category_access` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 340 | `routes/knowledge.py` | `/api/kb/search` | `GET` | `kb_search` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 341 | `routes/knowledge.py` | `/api/kb/files/assign` | `POST` | `assign_file_category` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 342 | `routes/knowledge.py` | `/api/personas` | `GET` | `get_personas` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 343 | `routes/knowledge.py` | `/api/kb/files/view/<file_id>` | `GET` | `view_kb_file` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 344 | `routes/knowledge.py` | `/api/kb/page-preview` | `GET` | `get_kb_page_preview` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 345 | `routes/knowledge.py` | `/api/kb/compare` | `POST` | `compare_knowledge_base_files` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 346 | `routes/knowledge.py` | `/api/csv/<file_id>` | `GET/POST` | `manage_csv_combined` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 347 | `routes/knowledge.py` | `/api/txt/<file_id>` | `GET/POST` | `manage_txt` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 348 | `routes/knowledge.py` | `/api/sync` | `POST` | `sync_kb` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 349 | `routes/knowledge.py` | `/api/kb/reprocess/<file_id>` | `POST` | `kb_reprocess_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 350 | `routes/knowledge.py` | `/api/prune` | `POST` | `prune_kb_route` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 351 | `routes/knowledge.py` | `/api/wipe` | `POST` | `wipe` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 352 | `routes/line_webhook.py` | `/api/line/webhook` | `POST` | `line_webhook` | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1: LINE OA Webhook และ Flex Message |
| 353 | `routes/line_webhook.py` | `/api/line/groups` | `GET` | `get_line_groups` | **เก็บ** | กรณี §3.3: จัดการกลุ่ม LINE (กำหนดให้เก็บตาม §3.3) |
| 354 | `routes/line_webhook.py` | `/api/line/groups/bind` | `POST` | `bind_line_group` | **เก็บ** | กรณี §3.3: จัดการกลุ่ม LINE (กำหนดให้เก็บตาม §3.3) |
| 355 | `routes/line_webhook.py` | `/api/line/groups/unbind/<group_id>` | `DELETE` | `unbind_line_group` | **เก็บ** | กรณี §3.3: จัดการกลุ่ม LINE (กำหนดให้เก็บตาม §3.3) |
| 356 | `routes/line_webhook.py` | `/api/line/groups/<group_id>/settings` | `POST/PUT` | `update_line_group_settings_route` | **เก็บ** | กรณี §3.3: จัดการกลุ่ม LINE (กำหนดให้เก็บตาม §3.3) |
| 357 | `routes/misc.py` | `/api/debug/routes` | `GET` | `list_routes` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 358 | `routes/misc.py` | `/api/version` | `GET` | `get_version` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 359 | `routes/misc.py` | `/uploads/social_feed/<path:filename>` | `GET` | `serve_social_uploads` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 360 | `routes/misc.py` | `/uploads/receipts_backup/<path:filename>` | `GET` | `serve_receipts_backup` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 361 | `routes/misc.py` | `/uploads/profiles/<path:filename>` | `GET` | `serve_profile_uploads` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 362 | `routes/misc.py` | `/uploads/group_chat/<path:filename>` | `GET` | `serve_group_chat_uploads` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 363 | `routes/misc.py` | `/uploads/dm_chat/<path:filename>` | `GET` | `serve_dm_chat_uploads` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 364 | `routes/misc.py` | `/uploads/group_profiles/<path:filename>` | `GET` | `serve_group_profile_uploads` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 365 | `routes/misc.py` | `/` | `GET` | `index` | **แก้** | หน้าหลัก SPA ปรับซ่อนเมนูนอกขอบเขต |
| 366 | `routes/misc.py` | `/login` | `GET` | `index` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ระบบยืนยันตัวตน, OTP, 2FA, OAuth, โปรไฟล์ |
| 367 | `routes/misc.py` | `/dashboard` | `GET` | `tax_expense_dashboard` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 368 | `routes/misc.py` | `/pricing` | `GET` | `pricing_page` | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: ระบบแพ็กเกจและชำระเงิน) |
| 369 | `routes/misc.py` | `/privacy` | `GET` | `privacy_page` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 370 | `routes/misc.py` | `/terms` | `GET` | `terms_page` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 371 | `routes/misc.py` | `/api/status` | `GET` | `status` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 372 | `routes/misc.py` | `/api/ping` | `GET` | `ping` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 373 | `routes/misc.py` | `/api/feedback` | `POST` | `feedback` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 374 | `routes/misc.py` | `/api/notifications` | `GET` | `get_notifications_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 375 | `routes/misc.py` | `/api/notifications/<int:notif_id>/read` | `POST` | `mark_notif_read_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 376 | `routes/misc.py` | `/api/notifications/read_all` | `POST` | `mark_all_read_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 377 | `routes/misc.py` | `/api/notifications/<int:notif_id>` | `DELETE` | `delete_notif_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 378 | `routes/misc.py` | `/api/notifications/delete_all` | `DELETE` | `delete_all_notifs_route` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 379 | `routes/misc.py` | `/manifest.json` | `GET` | `serve_manifest` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 380 | `routes/misc.py` | `/sw.js` | `GET` | `serve_sw` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 381 | `routes/misc.py` | `/favicon.ico` | `GET` | `serve_favicon` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 382 | `routes/misc.py` | `/game` | `GET` | `serve_game_frontend` | **ลบแล้ว (Group 1)** | อยู่นอกขอบเขต (ลบ route และโฟลเดอร์ `game ของฉัน/` แล้ว) |
| 383 | `routes/misc.py` | `/game/<path:path>` | `GET` | `serve_game_frontend` | **ลบแล้ว (Group 1)** | อยู่นอกขอบเขต (ลบ route และโฟลเดอร์ `game ของฉัน/` แล้ว) |
| 384 | `routes/misc.py` | `/api/security/audit-logs` | `GET` | `get_security_audit_logs` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 385 | `routes/misc.py` | `/api/security/health-status` | `GET` | `get_security_health` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 386 | `routes/misc.py` | `/api/security/export-report` | `GET` | `export_security_report` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 387 | `routes/misc.py` | `/api/security/verify-integrity` | `POST` | `verify_system_file_integrity` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 388 | `routes/misc.py` | `/api/kb/anomalies` | `GET` | `get_kb_anomalies` | **เก็บ** | อยู่ในขอบเขต S2.2, S3.1, S3.2: คลังความรู้ RAG และการจัดการไฟล์ |
| 389 | `routes/misc.py` | `/api/security/blacklist` | `GET` | `get_security_blacklist` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 390 | `routes/misc.py` | `/api/security/unblock-ip` | `POST` | `unblock_security_ip` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 391 | `routes/misc.py` | `/api/security/mask-pii` | `POST` | `test_mask_pii` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 392 | `routes/misc.py` | `/api/security/threat-intel` | `GET` | `get_security_threat_intel` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 393 | `routes/misc.py` | `/api/security/analyze-behavior` | `POST` | `analyze_user_behavior_endpoint` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 394 | `routes/misc.py` | `/health` | `GET` | `health_check` | **เก็บ** | อยู่ในขอบเขต S5.4, S5.7: แดชบอร์ดสถิติ, Audit Logs และ System Health |
| 395 | `routes/org_admin.py` | `/api/org/security/policy` | `GET` | `get_security_policy` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 396 | `routes/org_admin.py` | `/api/org/security/policy` | `POST` | `save_security_policy` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 397 | `routes/org_admin.py` | `/api/org/security/my-status` | `GET` | `my_security_status` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 398 | `routes/org_admin.py` | `/api/org/security/members` | `GET` | `security_members` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 399 | `routes/org_admin.py` | `/api/org/overview` | `GET` | `org_overview` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 400 | `routes/org_admin.py` | `/api/org/invites` | `GET` | `list_invites` | **ลบ** | อยู่นอกขอบเขต (ฟังก์ชันสร้าง/สลับองค์กร/คำเชิญข้ามองค์กรในระบบ Multi-tenant) |
| 401 | `routes/org_admin.py` | `/api/org/invites/<token>` | `DELETE` | `revoke_invite` | **ลบ** | อยู่นอกขอบเขต (ฟังก์ชันสร้าง/สลับองค์กร/คำเชิญข้ามองค์กรในระบบ Multi-tenant) |
| 402 | `routes/org_admin.py` | `/api/org/members/import` | `POST` | `import_members` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 403 | `routes/org_admin.py` | `/api/org/members/<username>/offboard` | `POST` | `offboard_member` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 404 | `routes/org_admin.py` | `/api/org/audit` | `GET` | `org_audit` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 405 | `routes/org_admin.py` | `/api/org/audit/export` | `GET` | `org_audit_export` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 406 | `routes/org_admin.py` | `/api/org/access/categories` | `GET` | `access_categories` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 407 | `routes/org_admin.py` | `/api/org/access/categories/<int:cat_id>/departments` | `POST` | `set_access_departments` | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก/แผนก/สิทธิ์ แต่ต้องปรับให้ผูกกับองค์กรเดียว (Strategy A) |
| 408 | `routes/org_admin.py` | `/api/org/usage-dashboard` | `GET` | `usage_dashboard` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 409 | `routes/org_admin.py` | `/api/org/approvals` | `GET` | `list_approvals` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 410 | `routes/org_admin.py` | `/api/org/approvals/<int:req_id>/decide` | `POST` | `decide_approval` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 411 | `routes/org_admin.py` | `/api/org/attendance/settings` | `GET` | `attendance_settings_get` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 412 | `routes/org_admin.py` | `/api/org/attendance/settings` | `POST` | `attendance_settings_save` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 413 | `routes/org_admin.py` | `/api/org/attendance/summary` | `GET` | `attendance_month_summary` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 414 | `routes/org_admin.py` | `/api/org/line/richmenus` | `GET` | `richmenu_status` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 415 | `routes/org_admin.py` | `/api/org/line/richmenus/setup` | `POST` | `richmenu_setup` | **แก้** | ปรับปรุงให้รองรับองค์กรเดียว (Single Org Default) |
| 416 | `routes/quotation_crm.py` | `/api/reconcile/save` | `POST` | `save_reconcile_entry` | **เก็บ** | อยู่ในขอบเขต S3.1, S5.1, S5.6: Google Drive, OCR สลิป, กระทบยอด และกฎบัญชี |
| 417 | `routes/quotation_crm.py` | `/api/export/pdf` | `POST` | `export_pdf` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 418 | `routes/quotation_crm.py` | `/api/ai/extract-tasks` | `POST` | `extract_tasks_route` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 419 | `routes/quotation_crm.py` | `/api/quotation/create` | `POST` | `create_quotation` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 420 | `routes/quotation_crm.py` | `/api/dashboard/financial-insights` | `GET` | `financial_insights` | **เก็บ** | อยู่ในขอบเขต S5.8: ระบบใบเสนอราคาและ CRM พื้นฐาน |
| 421 | `routes/social.py` | `/api/maps/search` | `GET` | `maps_search_places` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ geocoding proxy routes แล้ว) |
| 422 | `routes/social.py` | `/api/maps/reverse` | `GET` | `maps_reverse_geocode` | **ลบแล้ว (Group 2)** | อยู่นอกขอบเขต (ลบ geocoding proxy routes แล้ว) |
| 423 | `routes/social.py` | `/api/link-preview` | `GET` | `get_link_preview` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 424 | `routes/social.py` | `/api/kanban/auto-generate` | `POST` | `auto_generate_kanban` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 425 | `routes/social.py` | `/api/posts` | `GET/POST` | `manage_posts` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 426 | `routes/social.py` | `/api/posts/<int:pid>` | `DELETE/PUT` | `update_delete_post` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 427 | `routes/social.py` | `/api/posts/<int:pid>/pin` | `POST` | `pin_post_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 428 | `routes/social.py` | `/api/posts/<int:pid>/comments` | `GET/POST` | `manage_comments` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 429 | `routes/social.py` | `/api/posts/<int:pid>/view` | `POST` | `record_post_view_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 430 | `routes/social.py` | `/api/posts/<int:pid>/views` | `GET` | `get_post_views_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 431 | `routes/social.py` | `/api/posts/<int:pid>/comments/<int:cid>` | `DELETE` | `delete_comment_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 432 | `routes/social.py` | `/api/posts/<int:pid>/like` | `POST` | `post_like` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 433 | `routes/social.py` | `/api/posts/<int:pid>/react` | `POST` | `post_react` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 434 | `routes/social.py` | `/api/posts/<int:pid>/reactions` | `GET` | `get_reactions` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 435 | `routes/social.py` | `/api/posts/<int:pid>/summarize` | `POST` | `summarize_post_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 436 | `routes/social.py` | `/api/polls/<int:poll_id>/vote` | `POST` | `vote_poll_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 437 | `routes/social.py` | `/api/polls/<int:poll_id>/user_vote` | `GET` | `get_user_vote_route` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 438 | `routes/social.py` | `/api/feed/summarize` | `POST` | `feed_daily_summary` | **ลบแล้ว (Group 4)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 439 | `routes/social.py` | `/api/wiki` | `GET` | `list_wiki_pages` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 440 | `routes/social.py` | `/api/wiki` | `POST` | `create_wiki_page_route` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 441 | `routes/social.py` | `/api/wiki/<slug>` | `GET` | `get_wiki_page_route` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 442 | `routes/social.py` | `/api/wiki/<slug>` | `PUT` | `update_wiki_page_route` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 443 | `routes/social.py` | `/api/wiki/<slug>` | `DELETE` | `delete_wiki_page_route` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 444 | `routes/social.py` | `/api/kanban/board` | `GET` | `kanban_get_board` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 445 | `routes/social.py` | `/api/kanban/columns` | `POST` | `kanban_add_column` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 446 | `routes/social.py` | `/api/kanban/columns/<int:col_id>` | `PUT` | `kanban_update_column` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 447 | `routes/social.py` | `/api/kanban/columns/<int:col_id>` | `DELETE` | `kanban_delete_column` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 448 | `routes/social.py` | `/api/kanban/columns/reorder` | `POST` | `kanban_reorder_columns` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 449 | `routes/social.py` | `/api/kanban/cards` | `POST` | `kanban_add_card` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 450 | `routes/social.py` | `/api/kanban/cards/<int:card_id>` | `PUT` | `kanban_update_card` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 451 | `routes/social.py` | `/api/kanban/cards/<int:card_id>` | `DELETE` | `kanban_delete_card` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 452 | `routes/social.py` | `/api/kanban/cards/<int:card_id>/move` | `POST` | `kanban_move_card` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 453 | `routes/social.py` | `/api/wiki/pages` | `GET` | `wiki_list_pages` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 454 | `routes/social.py` | `/api/wiki/pages` | `POST` | `wiki_create_page` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 455 | `routes/social.py` | `/api/wiki/pages/<int:page_id>` | `GET` | `wiki_get_page` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 456 | `routes/social.py` | `/api/wiki/pages/<int:page_id>` | `PUT` | `wiki_update_page` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 457 | `routes/social.py` | `/api/wiki/pages/<int:page_id>` | `DELETE` | `wiki_delete_page` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 458 | `routes/social.py` | `/api/wiki/pages/<int:page_id>/export` | `GET` | `export_wiki_page` | **ลบแล้ว (Group 3)** | อยู่นอกขอบเขต (กลุ่ม C: ฟีเจอร์สังคม/แชททีม/เครื่องมือเสริมที่ไม่อยู่ในเล่ม) |
| 459 | `app_server.py` | `/api/csrf-token` | `GET` | `get_csrf_token_endpoint` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |
| 460 | `app_server.py` | `/api/csp-report` | `POST` | `csp_report_endpoint` | **เก็บ** | ฟังก์ชันระบบพื้นฐานที่จำเป็น |

---

## 2. Table Map (แผนที่ตารางฐานข้อมูล)

| ลำดับ | ชื่อตาราง | ประกาศใน | ผู้เรียกอ่าน (Readers) | ผู้เรียกเขียน (Writers) | คำตัดสิน | เหตุผล / การจัดการ |
|:---:|---|---|---|---|:---:|---|
| 1 | `_migrations` | `db/migrations.py`<br>`db/migrations.py` | `db/migrations.py` | `db/migrations.py` | **เก็บ** | ฟังก์ชันสนับสนุนระบบหลัก |
| 2 | `ai_category_rules` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S5.6: กฎจำแนกหมวดบัญชีของ AI |
| 3 | `ai_personas` | `db/schema.py` | `db/schema.py`<br>`db/users.py`<br>`routes/admin.py` | `db/schema.py`<br>`db/users.py`<br>`routes/admin.py` | **เก็บ** | อยู่ในขอบเขต S2.2, S6: คลังความรู้ RAG สิทธิ์ตามแผนก และ AI Persona |
| 4 | `app_settings` | `db/schema.py` | `db/settings.py` | - | **เก็บ** | ฟังก์ชันสนับสนุนระบบหลัก |
| 5 | `approval_requests` | `db/org_features.py` | `db/org_features.py` | `db/org_features.py` | **เก็บ** | อยู่ในขอบเขต S5.2: ระบบการลาและอนุมัติ |
| 6 | `audit_logs` | `db/schema.py`<br>`db/schema.py`<br>`db/schema.py` | `db/security.py`<br>`routes/org_admin.py` | `db/security.py` | **เก็บ** | อยู่ในขอบเขต S5.7: บันทึกกิจกรรมระบบ (Audit Logs) |
| 7 | `chat_rooms` | `db/schema.py` | `app_server.py`<br>`db/chat.py`<br>`db/orgs.py`<br>*(+4 ไฟล์)* | `app_server.py`<br>`db/chat.py`<br>`db/orgs.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 8 | `comments` | `db/schema.py` | `db/schema.py`<br>`db/social.py` | `db/schema.py`<br>`db/social.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 9 | `crm_activities` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S5.8: ใบเสนอราคาและ CRM พื้นฐาน |
| 10 | `crm_customers` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S5.8: ใบเสนอราคาและ CRM พื้นฐาน |
| 11 | `crm_deals` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S5.8: ใบเสนอราคาและ CRM พื้นฐาน |
| 12 | `custom_expense_categories` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **ถามเจ้าของ** | กรณี §3.3: หมวดรายจ่าย/เบิกจ่าย (เกี่ยวพันกับรายรับ-รายจ่าย ค่าเริ่มต้น: เก็บ/ซ่อนเมนูภาษี) |
| 13 | `db_tasks` | `task_tracker.py` | `task_tracker.py` | `task_tracker.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: กระดาน Kanban) |
| 14 | `drive_logs` | `db/schema.py` | `db/finance.py`<br>`db/settings.py`<br>`google_drive_service.py`<br>*(+2 ไฟล์)* | `db/finance.py`<br>`db/settings.py`<br>`google_drive_service.py` | **เก็บ** | อยู่ในขอบเขต S3.1, S3.2: การจัดการไฟล์, Google Drive, SHA-256 |
| 15 | `events` | `db/schema.py` | `db/settings.py`<br>`routes/chat.py` | `db/settings.py` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบตาราง) |
| 16 | `expense_claims` | `db/schema.py` | `routes/features.py` | `db/finance.py`<br>`db/schema.py` | **ถามเจ้าของ** | กรณี §3.3: หมวดรายจ่าย/เบิกจ่าย (เกี่ยวพันกับรายรับ-รายจ่าย ค่าเริ่มต้น: เก็บ/ซ่อนเมนูภาษี) |
| 17 | `file_integrity_records` | `db/schema.py` | `db/security.py` | `db/security.py` | **เก็บ** | อยู่ในขอบเขต S3.1, S3.2: การจัดการไฟล์, Google Drive, SHA-256 |
| 18 | `group_messages` | `db/schema.py` | - | - | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 19 | `ip_blacklist` | `db/schema.py` | `db/security.py` | `db/security.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 20 | `kanban_cards` | `db/schema.py`<br>`db/social.py` | `db/social.py`<br>`db/users.py` | `db/social.py`<br>`db/users.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: กระดาน Kanban) |
| 21 | `kanban_columns` | `db/schema.py`<br>`db/social.py` | `db/social.py` | `db/social.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: กระดาน Kanban) |
| 22 | `kb_categories` | `db/schema.py` | `db/org_features.py`<br>`db/settings.py`<br>`db/users.py`<br>*(+1 ไฟล์)* | `db/settings.py`<br>`db/users.py` | **เก็บ** | อยู่ในขอบเขต S2.2, S6: คลังความรู้ RAG สิทธิ์ตามแผนก และ AI Persona |
| 23 | `kb_category_departments` | `db/org_features.py` | `db/org_features.py`<br>`db/users.py` | `db/org_features.py` | **เก็บ** | อยู่ในขอบเขต S2.2, S6: คลังความรู้ RAG สิทธิ์ตามแผนก และ AI Persona |
| 24 | `leave_comments` | `db/schema.py` | `db/leave.py` | `db/leave.py` | **เก็บ** | อยู่ในขอบเขต S5.2: ระบบการลาและอนุมัติ |
| 25 | `leave_requests` | `db/schema.py`<br>`db/schema.py` | `db/leave.py`<br>`db/settings.py`<br>`routes/admin.py` | `db/leave.py` | **เก็บ** | อยู่ในขอบเขต S5.2: ระบบการลาและอนุมัติ |
| 26 | `likes` | `db/schema.py` | `db/chat.py`<br>`db/schema.py`<br>`db/social.py` | `db/chat.py`<br>`db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 27 | `line_broadcast_history` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1, §3.3: LINE OA Webhook, Flex, ผูกบัญชี, จัดการกลุ่ม LINE |
| 28 | `line_event_inbox` | `line_inbox.py` | `line_inbox.py` | `line_inbox.py` | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1, §3.3: LINE OA Webhook, Flex, ผูกบัญชี, จัดการกลุ่ม LINE |
| 29 | `line_group_mappings` | `db/schema.py` | `billing.py`<br>`db/leave.py`<br>`db/orgs.py`<br>*(+1 ไฟล์)* | `db/orgs.py`<br>`routes/admin.py` | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1, §3.3: LINE OA Webhook, Flex, ผูกบัญชี, จัดการกลุ่ม LINE |
| 30 | `line_rich_menus` | `db/org_features.py` | `db/org_features.py` | - | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1, §3.3: LINE OA Webhook, Flex, ผูกบัญชี, จัดการกลุ่ม LINE |
| 31 | `login_attempts` | `db/org_security.py`<br>`db/schema.py`<br>`db/users.py` | `db/org_security.py`<br>`db/security.py`<br>`db/users.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 32 | `lunch_places` | `db/schema.py` | `db/schema.py`<br>`db/social.py`<br>`routes/admin.py` | `db/schema.py`<br>`db/social.py`<br>`routes/admin.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: สุ่มร้านอาหาร) |
| 33 | `meeting_notes` | `db/schema.py` | `db/social.py` | `db/social.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: บันทึกการประชุม AI) |
| 34 | `message_read_receipts` | `db/schema.py` | `db/chat.py` | - | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 35 | `messages` | `db/schema.py` | `db/chat.py`<br>`db/org_features.py`<br>`db/settings.py`<br>*(+4 ไฟล์)* | `db/chat.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 36 | `notifications` | `db/schema.py` | `app_server.py`<br>`notification_db.py` | `app_server.py`<br>`notification_db.py` | **เก็บ** | ฟังก์ชันสนับสนุนระบบหลัก |
| 37 | `oauth_states` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 38 | `offline_upload_queue` | `db/schema.py` | `db/finance.py`<br>`tools/offline_storage.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S3.1, S3.2: การจัดการไฟล์, Google Drive, SHA-256 |
| 39 | `org_announcements` | `db/schema.py`<br>`db/schema.py` | `db/orgs.py` | `db/orgs.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 40 | `org_attendance_settings` | `db/attendance_settings.py`<br>`db/schema.py` | `db/attendance_settings.py` | - | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 41 | `org_flex_settings` | `db/orgs.py`<br>`db/schema.py` | `db/orgs.py` | `db/orgs.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 42 | `org_google_tokens` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 43 | `org_invite_tokens` | `db/schema.py` | `db/org_security.py`<br>`db/orgs.py` | `db/org_security.py`<br>`db/orgs.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม A: เชิญสมาชิกข้ามองค์กร / สมัครองค์กรใหม่) |
| 44 | `org_line_configs` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 45 | `org_security_policies` | `db/org_security.py` | `db/org_security.py` | `db/org_security.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 46 | `organization_allowed_emails` | `db/schema.py` | `db/orgs.py`<br>`db/users.py` | `db/orgs.py`<br>`db/users.py`<br>`routes/auth.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม A: เชิญสมาชิกข้ามองค์กร / สมัครองค์กรใหม่) |
| 47 | `organization_departments` | `db/schema.py` | `db/org_features.py`<br>`db/orgs.py` | `db/orgs.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 48 | `organization_members` | `db/schema.py` | `billing.py`<br>`db/attendance_settings.py`<br>`db/chat.py`<br>*(+11 ไฟล์)* | `db/orgs.py`<br>`routes/org_admin.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 49 | `organization_profiles` | `db/schema.py` | `db/orgs.py`<br>`google_drive_service.py` | `db/orgs.py` | **แก้** | อยู่ในขอบเขต (S5.5): ข้อมูลสมาชิก/แผนก/นโยบาย ปรับให้ผูกกับองค์กรเดี่ยว |
| 50 | `organizations` | `db/schema.py` | `billing.py`<br>`db/org_security.py`<br>`db/orgs.py`<br>*(+6 ไฟล์)* | `billing.py`<br>`db/orgs.py` | **แก้** | อยู่ในขอบเขต แต่ปรับเป็นองค์กรเดียว (Strategy A: ล็อก DEFAULT_ORG_ID=1) |
| 51 | `password_reset_otps` | `db/schema.py`<br>`db/users.py` | `db/users.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 52 | `password_reset_tokens` | `db/schema.py`<br>`db/users.py` | `db/users.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 53 | `pending_edits` | `db/schema.py` | `db/chat.py` | `db/chat.py` | **เก็บ** | อยู่ในขอบเขต S3.1, S3.2: การจัดการไฟล์, Google Drive, SHA-256 |
| 54 | `pending_line_links` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1, §3.3: LINE OA Webhook, Flex, ผูกบัญชี, จัดการกลุ่ม LINE |
| 55 | `poll_options` | `db/schema.py` | `db/chat.py`<br>`db/schema.py` | `db/chat.py`<br>`db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 56 | `poll_votes` | `db/schema.py` | `db/chat.py`<br>`db/schema.py`<br>`db/users.py` | `db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 57 | `polls` | `db/schema.py` | `db/chat.py`<br>`db/schema.py` | `db/chat.py`<br>`db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 58 | `post_views` | `db/schema.py` | `db/schema.py`<br>`db/social.py` | `db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 59 | `posts` | `db/schema.py` | `db/schema.py`<br>`db/settings.py`<br>`db/social.py`<br>*(+2 ไฟล์)* | `db/schema.py`<br>`db/social.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล ฟีด โพสต์ คอมเมนต์ โพล) |
| 60 | `private_message_read_status` | `db/schema.py` | `db/chat.py`<br>`db/users.py` | `db/chat.py`<br>`db/users.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 61 | `private_messages` | `db/schema.py` | `db/chat.py`<br>`db/users.py`<br>`routes/chat.py` | `db/chat.py`<br>`db/users.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 62 | `push_subscriptions` | `db/schema.py` | `db/settings.py` | `db/settings.py` | **เก็บ** | ฟังก์ชันสนับสนุนระบบหลัก |
| 63 | `qr_login_tokens` | `db/schema.py`<br>`db/users.py` | `db/users.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 64 | `quotations` | `db/schema.py` | `db/finance.py` | `db/finance.py` | **เก็บ** | อยู่ในขอบเขต S5.8: ใบเสนอราคาและ CRM พื้นฐาน |
| 65 | `room_members` | `db/schema.py` | `db/chat.py`<br>`db/orgs.py`<br>`db/schema.py`<br>*(+2 ไฟล์)* | `db/chat.py`<br>`db/orgs.py`<br>`db/schema.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 66 | `room_messages` | `db/schema.py` | `db/chat.py`<br>`db/users.py`<br>`routes/chat.py` | `db/chat.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: แชททีม/กลุ่ม/ส่วนตัว เล่มระบุเฉพาะถามตอบ AI) |
| 67 | `schedules` | `db/schema.py` | `app_server.py`<br>`db/leave.py`<br>`db/settings.py`<br>*(+1 ไฟล์)* | `db/chat.py`<br>`db/leave.py`<br>`db/schema.py` | **ถามเจ้าของ** | กรณี §3.3: ปฏิทิน/ตารางงาน (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบตาราง) |
| 68 | `search_history` | `db/schema.py` | `db/users.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S2.2, S6: คลังความรู้ RAG สิทธิ์ตามแผนก และ AI Persona |
| 69 | `stripe_processed_events` | `db/schema.py` | `db/billing.py` | `db/billing.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม B: โควตาตามแพ็กเกจ และ Stripe webhook) |
| 70 | `time_attendance` | `db/schema.py` | `db/attendance_settings.py`<br>`db/leave.py`<br>`routes/admin.py`<br>*(+2 ไฟล์)* | `db/leave.py`<br>`routes/admin.py`<br>`tools/migrate_attendance_tz.py` | **เก็บ** | อยู่ในขอบเขต S5.3: บันทึกเวลาเข้า-ออกงานและพิกัด |
| 71 | `usage_tracking` | `billing.py`<br>`db/schema.py` | `billing.py`<br>`db/orgs.py`<br>`db/users.py` | `billing.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม B: โควตาตามแพ็กเกจ และ Stripe webhook) |
| 72 | `user_category_access` | `db/schema.py` | `db/users.py`<br>`routes/knowledge.py` | `db/users.py` | **เก็บ** | อยู่ในขอบเขต S2.2, S6: คลังความรู้ RAG สิทธิ์ตามแผนก และ AI Persona |
| 73 | `user_google_tokens` | `db/schema.py` | `db/orgs.py`<br>`db/settings.py`<br>`db/users.py`<br>*(+1 ไฟล์)* | `db/settings.py`<br>`routes/auth.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 74 | `user_leave_quotas` | `db/schema.py` | `db/leave.py` | `db/leave.py` | **เก็บ** | อยู่ในขอบเขต S5.2: ระบบการลาและอนุมัติ |
| 75 | `user_profiles` | `db/schema.py` | `billing.py`<br>`db/chat.py`<br>`db/leave.py`<br>*(+9 ไฟล์)* | `app_server.py`<br>`db/chat.py`<br>`db/orgs.py`<br>*(+1 ไฟล์)* | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 76 | `user_settings` | `db/schema.py` | `db/chat.py`<br>`db/leave.py`<br>`db/org_features.py`<br>*(+6 ไฟล์)* | `app_server.py`<br>`db/orgs.py`<br>`db/settings.py`<br>*(+4 ไฟล์)* | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 77 | `user_status` | `db/schema.py` | `db/chat.py`<br>`routes/chat.py` | `db/chat.py` | **เก็บ** | อยู่ในขอบเขต S1.1-S1.4: ผู้ใช้ การเข้าสู่ระบบ ความปลอดภัย OTP, 2FA, QR Login |
| 78 | `wiki_pages` | `db/schema.py`<br>`db/schema.py` | `db/social.py` | `db/social.py`<br>`knowledge_harvester.py` | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ระบบวิกิองค์กร) |

---

## 3. Frontend Map (แผนที่ส่วนติดต่อผู้ใช้)

### 3.1 หน้าจอ SPA (Single Page Application Views)

| View ID | ชื่อหน้าจอ / หน้าที่ | คำตัดสิน | เหตุผล / ความสอดคล้องกับเล่ม |
|---|---|:---:|---|
| `home` | หน้าหลัก (Dashboard & Summary) | **เก็บ** | อยู่ในขอบเขต: สรุปภาพรวมองค์กร กิจกรรมวันนี้ แจ้งเตือนด่วน |
| `chat` | แชทกับ AI (OrgChat AI) | **แก้** | อยู่ในขอบเขต S2.3: ปรับตัดแท็บแชททีม/กลุ่ม เหลือเฉพาะถามตอบ AI |
| `feed` | ฟีดข่าวสาร/โพสต์ทีม | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: โซเชียล/ฟีดข่าว) |
| `dashboard` | แดชบอร์ดสถิติรายรับ-รายจ่าย & AI | **แก้** | อยู่ในขอบเขต S5.4: แสดงกราฟรายรับรายจ่ายจาก Sheets และสถิติ AI (ตัดส่วนแพ็กเกจ) |
| `quotation` | ใบเสนอราคา (Quotations) | **เก็บ** | อยู่ในขอบเขต S5.8: จัดทำและส่งออกใบเสนอราคา |
| `crm` | ลูกค้าสัมพันธ์ (CRM) | **เก็บ** | อยู่ในขอบเขต S5.8: ข้อมูลลูกค้าและดีลการค้า |
| `attendance` | ลงเวลาทำงาน (Time Attendance) | **เก็บ** | อยู่ในขอบเขต S5.3: บันทึกเวลาเข้า-ออกงาน พิกัด GPS |
| `leave` | ระบบการลา (Leave Management) | **เก็บ** | อยู่ในขอบเขต S5.2: ยื่นใบลา ตรวจสอบสิทธิ์ และอนุมัติ |
| `kb` | คลังความรู้องค์กร (Knowledge Base) | **เก็บ** | อยู่ในขอบเขต S2.2: อัปโหลดเอกสาร RAG และตั้งค่าหมวดหมู่ |
| `drive` | จัดการไฟล์ & Google Drive | **เก็บ** | อยู่ในขอบเขต S3.1: เรียกดูและอัปโหลดไฟล์สู่ Google Drive |
| `reconciliation` | กระทบยอดสลิป (Bank Reconciliation) | **เก็บ** | อยู่ในขอบเขต S5.1: ตรวจสอบสลิปเทียบกับ Google Sheets |
| `org` | จัดการองค์กรและสมาชิก (Organization & Members) | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิก แผนก สิทธิ์ แต่ตัดแท็บสลับองค์กร/โควตาแพ็กเกจ |
| `line-groups` | จัดการกลุ่ม LINE (LINE Groups) | **เก็บ** | กรณี §3.3: ผูกกลุ่ม LINE กับคลังความรู้/บอท |
| `security-audit` | ความปลอดภัยและบันทึกกิจกรรม (Audit Logs) | **เก็บ** | อยู่ในขอบเขต S5.7: ดูประวัติการใช้งานและกิจกรรมสำคัญ |
| `settings` | การตั้งค่าผู้ใช้และระบบ | **เก็บ** | อยู่ในขอบเขต: โปรไฟล์, 2FA, รหัสผ่าน, ธีม |
| `notifications` | ศูนย์แจ้งเตือน | **เก็บ** | อยู่ในขอบเขต: แสดงการแจ้งเตือนงาน การลา |
| `kanban` | กระดานงาน Kanban | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: เครื่องมือติดตามงาน Kanban) |
| `meetings` | บันทึกการประชุม AI | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: บันทึกประชุม AI) |
| `wiki` | คลังความรู้ทีม Wiki | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ระบบวิกิองค์กร) |
| `whiteboard` | กระดานไวท์บอร์ด | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: ไวท์บอร์ดวาดเขียน) |
| `viz` | ระบบแสดงผลข้อมูลภาพ (Data Viz) | **ลบ** | อยู่นอกขอบเขต (กลุ่ม C: เครื่องมือเสริม) |
| `plan` | เลือกแพ็กเกจและอัปเกรด (Pricing Plans) | **ลบแล้ว (Group 6)** | อยู่นอกขอบเขต (กลุ่ม B: หน้าชำระเงินและเลือกแพ็กเกจ) |
| `super-admin` | คอนโซลผู้ดูแลระบบสูงสุด (Superadmin Console) | **ลบแล้ว (Group 7)** | อยู่นอกขอบเขต (กลุ่ม A: จัดการหลายองค์กร) |
| `calendar` | ปฏิทินและนัดหมาย (Calendar & Events) | **ถามเจ้าของ** | กรณี §3.3: เล่มระบุเฉพาะกำหนดการบนหน้าหลัก (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| `wht` | ภาษีหัก ณ ที่จ่าย (Withholding Tax ภ.ง.ด.3/53) | **ลบแล้ว (Group 5)** | กรณี §3.3: เกินขอบเขต OCR->Sheets (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| `receipt-replacement` | ใบแทนใบเสร็จ / ใบสำคัญจ่าย | **ลบแล้ว (Group 5)** | กรณี §3.3: เกินขอบเขต OCR->Sheets (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |
| `reply-assistant` | ผู้ช่วยตอบแชทลูกค้า (Reply Assistant) | **ถามเจ้าของ** | กรณี §3.3: เครื่องมือช่วยตอบลูกค้า (ค่าเริ่มต้น: ซ่อนเมนู ไม่ลบ) |

### 3.2 ไฟล์ JavaScript (`static/js/`)

| ไฟล์ | ขนาด (KB) | คำตัดสิน | เหตุผล / การจัดการ |
|---|:---:|:---:|---|
| `chat.js` | 1013.7 KB | **แก้** | เก็บส่วนถามตอบ AI ตัดส่วน WebRTC/โทร/แชททีม/ช่องทางกลุ่ม |
| `core.js` | 82.9 KB | **เก็บ** | ระบบพื้นฐาน Socket.IO, Toast, Modal, ธีม |
| `kb.js` | 93.0 KB | **เก็บ** | อยู่ในขอบเขต S2.2: อัปโหลดไฟล์ RAG หมวดหมู่ |
| `attendance.js` | 62.5 KB | **เก็บ** | อยู่ในขอบเขต S5.3: ระบบลงเวลา GPS |
| `sheets-reconcile.js` | 64.2 KB | **เก็บ** | อยู่ในขอบเขต S5.1: กระทบยอดสลิปและ Google Sheets |
| `financial-dashboard.js` | 98.0 KB | **แก้** | อยู่ในขอบเขต S5.4: เก็บส่วนกราฟรายรับรายจ่าย ซ่อนส่วนภาษีหัก ณ ที่จ่าย |
| `org_features.js` | 31.7 KB | **แก้** | อยู่ในขอบเขต S5.5: จัดการสมาชิกและสิทธิ์ ปรับเป็นองค์กรเดียว |
| `org_admin.js` | 28.9 KB | **แก้** | อยู่ในขอบเขต S5.5: สมาชิก แผนก บทบาท ปรับตัดส่วน multi-tenant |
| `line-oa.js` | 31.9 KB | **เก็บ** | อยู่ในขอบเขต S2.1, S4.1: จัดการข้อความ Flex และ LINE OA |
| `line-groups-modal.js` | 33.4 KB | **เก็บ** | กรณี §3.3: จัดการกลุ่ม LINE |
| `admin.js` | 10.5 KB | **แก้** | จัดการผู้ใช้และสิทธิ์ ปรับเป็นองค์กรเดียว |
| `appearance.js` | 8.6 KB | **เก็บ** | การตั้งค่าฟอนต์ ธีม โหมดสว่าง/มืด |
| `audit_labels.js` | 4.8 KB | **เก็บ** | คำแปลและการแสดงผล Audit Logs (S5.7) |
| `org_tabs_ui.js` | 3.9 KB | **แก้** | สลับแท็บองค์กร ซ่อนแท็บที่เกี่ยวกับแพ็กเกจ/องค์กรภายนอก |
| `ui_polish.js` | 3.0 KB | **เก็บ** | แอนิเมชันและการแสดงผล UI ทั่วไป |
| `sound-fx.js` | 4.4 KB | **เก็บ** | เอฟเฟกต์เสียงแจ้งเตือน |
| `settings_ui.js` | 1.8 KB | **เก็บ** | หน้าตั้งค่าโปรไฟล์ผู้ใช้ |
| `plans-modal.js` | 33.7 KB | **ลบ** | อยู่นอกขอบเขต (กลุ่ม B: โมดอลเลือกแพ็กเกจ PRO/FREE/BUSINESS) |
| `billing.js` | 1.5 KB | **ลบ** | อยู่นอกขอบเขต (กลุ่ม B: สคริปต์ตรวจสถานะแพ็กเกจและโควตา) |

### 3.3 หน้าเว็บแยก (Standalone HTML Templates ใน `templates/`)

| ไฟล์ HTML | ขนาด | คำตัดสิน | เหตุผล |
|---|---|:---:|---|
| `index.html` | ~1,000 KB | **แก้** | หน้าหลักแบบ SPA ต้องตัดแท็บ/เมนูที่อยู่นอกขอบเขตออก |
| `forgot_password.html` | 18.7 KB | **เก็บ** | หน้าขอกู้รหัสผ่านด้วย OTP ตามขอบเขต S1.3 |
| `reset_password.html` | 16.5 KB | **เก็บ** | หน้ารีเซ็ตรหัสผ่านใหม่ด้วย OTP ตามขอบเขต S1.3 |
| `privacy.html` | 9.8 KB | **เก็บ** | หน้านโยบายความเป็นส่วนตัว |
| `terms.html` | 7.1 KB | **เก็บ** | หน้าเงื่อนไขการใช้งาน |
| `signup.html` | 23.6 KB | **ลบ** | หน้าสมัครและสร้างองค์กรใหม่ (กลุ่ม A: Multi-tenant) |
| `join_org.html` | 16.2 KB | **ลบ** | หน้ารับคำเชิญเข้าร่วมองค์กรอื่น (กลุ่ม A: Multi-tenant) |
| `onboarding.html` | 31.2 KB | **ลบ** | หน้า Onboarding ตั้งค่าองค์กรใหม่ (กลุ่ม A: Multi-tenant) |
| `superadmin.html` | 165.1 KB | **ลบ** | หน้าจัดการระบบและองค์กรส่วนกลาง (กลุ่ม A: Superadmin) |
| `pricing.html` | 22.7 KB | **ลบ** | หน้าราคาและแพ็กเกจ (กลุ่ม B: Billing/Plans) |
| `tax_expense_dashboard.html` | 187.0 KB | **ถามเจ้าของ** | หน้าภาษีหัก ณ ที่จ่าย ภ.ง.ด.3/53 (กลุ่ม D/§3.3: ค่าเริ่มต้น ซ่อนแต่ยังไม่ลบ) |

---

## 4. Dependency Map (แผนที่การอ้างอิงของโมดูลที่เตรียมลบ)

ตารางนี้บันทึกผลการสำรวจด้วย `grep` เพื่อระบุว่าไฟล์เป้าหมายที่จะลบในขั้นถัดไป ถูกนำเข้า (import) หรือเรียกใช้งานที่ใดบ้าง เพื่อวางแผนปลดการเชื่อมโยง (decoupling) ก่อนลบจริง ป้องกันระบบพัง:

### 4.billing — `billing.py` (ระบบจัดการแพ็กเกจ โควตา และสิทธิ์การใช้งาน)

⚠️ **พบการเรียกใช้ใน 16 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `app_server.py` | 4 | `L61: import billing`<br>`L228: billing.init_billing_tables()`<br>`L937: if billing.get_effective_plan(org_id) == "free":` |
| `db/billing.py` | 6 | `L66: """Convenience forwarder to top-level billing.get_effective_plan."""`<br>`L68: import billing`<br>`L69: return billing.get_effective_plan(org_id)` |
| `db/orgs.py` | 2 | `L619: import billing as app_billing`<br>`L624: import billing as app_billing` |
| `routes/admin.py` | 42 | `L33: import billing`<br>`L1161: status = billing.get_billing_status(org_id)`<br>`L1184: billing.set_org_plan(org_id, target_plan, end_iso)` |
| `routes/auth.py` | 28 | `L28: import billing`<br>`L393: if not billing.has_feature(org_id, "google_sheets"):`<br>`L394: plan = billing.get_effective_plan(org_id)` |
| `routes/chat.py` | 6 | `L39: import billing`<br>`L339: _allowed, _used, _limit = billing.check_and_increment(_org_id, "ai_que`<br>`L345: "current_plan": billing.get_effective_plan(_org_id),` |
| `routes/features.py` | 2 | `L10: import billing`<br>`L969: allowed, used, limit = billing.check_and_increment(org_id, "ai_query_c` |
| `routes/file_upload.py` | 6 | `L38: import billing`<br>`L113: _kb_plan = billing.get_effective_plan(org_id)`<br>`L114: _kb_limit = billing.get_plan_config(_kb_plan)["limits"]["kb_files"]` |
| `routes/knowledge.py` | 1 | `L37: import billing` |
| `routes/line_webhook.py` | 6 | `L37: import billing`<br>`L1059: _ok, _used, _limit = billing.check_usage_allowed(_org_id, "expense_cou`<br>`L1603: _exp_ok, _exp_used, _exp_limit = billing.check_usage_allowed(_upload_o` |
| `routes/misc.py` | 6 | `L27: import billing`<br>`L203: org_plan = billing.get_effective_plan(org_id) if org_id else "free"`<br>`L220: if not billing.has_feature(org_id, "financial_dashboard"):` |
| `routes/quotation_crm.py` | 3 | `L37: import billing`<br>`L103: @billing.require_feature("export")`<br>`L507: _allowed, _used, _limit = billing.check_and_increment(org_id, "ai_quer` |
| `routes/social.py` | 2 | `L34: import billing`<br>`L1141: _tok = billing._get_line_token()` |
| `templates/index.html` | 1 | `L13018: <script src="/static/js/billing.js?v=5edfad35"></script>` |
| `tools/scan_all_class_methods.py` | 1 | `L83: import billing` |
| `tools/upgrade_org.py` | 2 | `L5: import billing`<br>`L55: billing.set_org_plan(org['id'], plan, expires_at if plan != "free" els` |

### 4.payment — `payment.py` (ระบบชำระเงินผ่าน Stripe / ช่องทางชำระเงิน)

⚠️ **พบการเรียกใช้ใน 9 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `app_server.py` | 2 | `L62: import payment`<br>`L234: if payment.is_configured() and payment.is_test_mode():` |
| `routes/admin.py` | 12 | `L34: import payment`<br>`L1168: if current_plan == "free" and sid and sid.startswith("cs_") and paymen`<br>`L1289: if not payment.is_configured():` |
| `routes/auth.py` | 3 | `L29: import payment`<br>`L2475: elif sid and payment.is_configured():`<br>`L2508: expires_at = payment.get_subscription_period_end(subscription_id)` |
| `routes/chat.py` | 1 | `L40: import payment` |
| `routes/file_upload.py` | 1 | `L39: import payment` |
| `routes/knowledge.py` | 1 | `L38: import payment` |
| `routes/line_webhook.py` | 1 | `L38: import payment` |
| `routes/quotation_crm.py` | 1 | `L38: import payment` |
| `routes/social.py` | 1 | `L35: import payment` |

### 4.db.billing — `db/billing.py` (ฐานข้อมูลการเงินและแพ็กเกจ)

⚠️ **พบการเรียกใช้ใน 14 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `app_server.py` | 2 | `L61: import billing`<br>`L1059: import billing as _billing` |
| `db/orgs.py` | 2 | `L619: import billing as app_billing`<br>`L624: import billing as app_billing` |
| `routes/admin.py` | 1 | `L33: import billing` |
| `routes/auth.py` | 1 | `L28: import billing` |
| `routes/chat.py` | 1 | `L39: import billing` |
| `routes/features.py` | 1 | `L10: import billing` |
| `routes/file_upload.py` | 1 | `L38: import billing` |
| `routes/knowledge.py` | 1 | `L37: import billing` |
| `routes/line_webhook.py` | 1 | `L37: import billing` |
| `routes/misc.py` | 1 | `L27: import billing` |
| `routes/quotation_crm.py` | 1 | `L37: import billing` |
| `routes/social.py` | 1 | `L34: import billing` |
| `tools/scan_all_class_methods.py` | 1 | `L83: import billing` |
| `tools/upgrade_org.py` | 1 | `L5: import billing` |

### 4.task_tracker — `task_tracker.py` (ระบบติดตามงาน Kanban)

⚠️ **พบการเรียกใช้ใน 9 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `app_server.py` | 1 | `L68: from task_tracker import db_task_tracker` |
| `routes/admin.py` | 1 | `L37: from task_tracker import db_task_tracker` |
| `routes/chat.py` | 1 | `L43: from task_tracker import db_task_tracker` |
| `routes/file_upload.py` | 1 | `L42: from task_tracker import db_task_tracker` |
| `routes/knowledge.py` | 1 | `L41: from task_tracker import db_task_tracker` |
| `routes/line_webhook.py` | 1 | `L41: from task_tracker import db_task_tracker` |
| `routes/quotation_crm.py` | 1 | `L41: from task_tracker import db_task_tracker` |
| `routes/social.py` | 1 | `L37: from task_tracker import db_task_tracker` |
| `tools/scan_all_class_methods.py` | 1 | `L71: import task_tracker` |

### 4.wiki_manager — `wiki_manager.py` (ระบบจัดการ Wiki)

✅ **ไม่พบผู้เรียกใช้ภายนอก** — ปลอดภัย สามารถลบได้ทันทีในขั้นที่ 4

### 4.routes.social — `routes/social.py` (Route โซเชียล ฟีด โพสต์ ไลก์ คอมเมนต์ โพล แชททีม)

⚠️ **พบการเรียกใช้ใน 2 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/_memcache.py` | 1 | `L168: from routes import social` |
| `routes/__init__.py` | 1 | `L13: from routes.social import social_bp` |

### 4.db.social — `db/social.py` (ฐานข้อมูลโซเชียล โพสต์ โพล Kanban)

⚠️ **พบการเรียกใช้ใน 1 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/_memcache.py` | 1 | `L168: from routes import social` |

### 4.webrtc_ice — `webrtc_ice.py` (ICE servers สำหรับโทรผ่านเว็บ/WebRTC)

⚠️ **พบการเรียกใช้ใน 2 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/chat.py` | 2 | `L2535: import webrtc_ice`<br>`L2536: return jsonify({"ok": True, **webrtc_ice.get_ice_config()})` |
| `static/js/chat.js` | 1 | `L16657: ? 'เชื่อมต่อไม่สำเร็จ — เครือข่ายของสองฝั่งอาจบล็อกการเชื่อมต่อตรง (ผู` |

### 4.browser_agent — `browser_agent.py` (AI ท่องเว็บอัตโนมัติ (Playwright/Browser Agent))

⚠️ **พบการเรียกใช้ใน 1 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/features.py` | 2 | `L959: from browser_agent import browser_agent`<br>`L975: result = browser_agent.execute_task(task_prompt)` |

### 4.web_crawler — `web_crawler.py` (ระบบดูดข้อมูลเว็บ)

⚠️ **พบการเรียกใช้ใน 6 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/chat.py` | 1 | `L47: import web_crawler` |
| `routes/file_upload.py` | 1 | `L46: import web_crawler` |
| `routes/knowledge.py` | 4 | `L45: import web_crawler`<br>`L106: crawler = web_crawler.WebCrawler(timeout=12, max_pages=1)`<br>`L150: result = web_crawler.ingest_website_url(` |
| `routes/line_webhook.py` | 1 | `L45: import web_crawler` |
| `routes/quotation_crm.py` | 1 | `L45: import web_crawler` |
| `tools/scan_all_class_methods.py` | 1 | `L77: import web_crawler` |

### 4.tts_engine — `tts_engine.py` (ระบบแปลงข้อความเป็นเสียง (Edge TTS))

⚠️ **พบการเรียกใช้ใน 5 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/chat.py` | 4 | `L48: import tts_engine`<br>`L159: cleaned = tts_engine.clean_text_for_tts(text)`<br>`L162: voice = data.get("voice", tts_engine.DEFAULT_VOICE)` |
| `routes/file_upload.py` | 1 | `L47: import tts_engine` |
| `routes/knowledge.py` | 1 | `L46: import tts_engine` |
| `routes/line_webhook.py` | 1 | `L50: import tts_engine` |
| `routes/quotation_crm.py` | 1 | `L46: import tts_engine` |

### 4.knowledge_harvester — `knowledge_harvester.py` (ระบบเก็บเกี่ยวความรู้จากแชท)

⚠️ **พบการเรียกใช้ใน 1 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `app_server.py` | 1 | `L69: from knowledge_harvester import KnowledgeHarvester` |

### 4.peak_service — `peak_service.py` (ระบบเชื่อมต่อโปรแกรมบัญชี PEAK (กรณี §3.3))

⚠️ **พบการเรียกใช้ใน 1 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/admin.py` | 4 | `L39: import peak_service`<br>`L5785: creds = peak_service.get_credentials(org_id)`<br>`L5806: peak_service.save_credentials(connect_id, password, user_token, org_id` |

### 4.payment_voucher_service — `payment_voucher_service.py` (ระบบออกใบสำคัญจ่าย (กรณี §3.3))

⚠️ **พบการเรียกใช้ใน 3 ไฟล์:**

| ไฟล์ผู้เรียก | จำนวนจุดที่พบ | ตัวอย่างการเรียกใช้ / ผลกระทบที่ต้องแก้ก่อนลบ |
|---|:---:|---|
| `routes/admin.py` | 2 | `L5952: import payment_voucher_service`<br>`L5972: abs_pdf_path, filename = payment_voucher_service.generate_batch_paymen` |
| `routes/line_webhook.py` | 2 | `L3628: import payment_voucher_service`<br>`L3675: abs_pdf_path, pdf_filename = payment_voucher_service.generate_receipt_` |
| `tools/scan_all_class_methods.py` | 1 | `L65: import payment_voucher_service` |


### ผลการดำเนินการ Group 4: ฟีด, โพล, แชททีม/กลุ่ม/ส่วนตัว, WebRTC (Social & Calls)
- **ไฟล์ที่ลบออกถาวร (`git rm`):**
  - `webai/webrtc_ice.py` (ระบบ ICE servers / STUN / TURN)
  - `webai/browser_agent.py` (เบราว์เซอร์อัตโนมัติ)
  - `webai/web_crawler.py` (เว็บครอว์เลอร์ดูดข้อมูลเว็บ)
  - `webai/tts_engine.py` (ระบบแปลงข้อความเป็นเสียง TTS)
  - `webai/knowledge_harvester.py` (ระบบเก็บเกี่ยวความรู้จากแชทอัตโนมัติ)
  - `webai/routes/social.py` (Blueprints และเส้นทางโซเชียล ฟีด โพสต์ ไลก์ คอมเมนต์ โพล)
  - `webai/db/social.py` (โมเดลฐานข้อมูลโซเชียล โพสต์ ไลก์ คอมเมนต์ โพล)
- **ไฟล์ที่ตัดการเรียกใช้/แก้ไข:**
  - `webai/routes/__init__.py`: ถอด `social_bp` ออกจาก `ALL_BLUEPRINTS`
  - `webai/db/__init__.py`: ถอด `from .social import *` และ seed kanban
  - `webai/routes/chat.py`: ตัด `/api/tts`, `/api/groups/*`, WebRTC signal & ICE routes และ calling socket events โดยคงไว้เฉพาะระบบแชท AI คุย 1:1 กับ AI
  - `webai/routes/features.py`: ตัด `/api/browser-agent/execute`
  - `webai/routes/knowledge.py`: ตัด web crawler routes
  - `webai/routes/file_upload.py`, `line_webhook.py`, `quotation_crm.py`: ถอด `import web_crawler`, `import tts_engine`
  - `webai/templates/index.html`: ลบ `<section id="view-feed">`, `#nav-feed`, `#editPostModal`, `#incomingCallModal`, `#activeCallModal`, และปุ่มโทรใน chat header
  - `webai/tests/`: ปรับปรุง `test_fixes_r2_r3_f1_f3_f5.py`, `test_p2_db_integrity.py`, `test_hardening.py`, `test_missing_attributes.py` ให้ข้าม/ตัดฟังก์ชันที่ถูกลบออก
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - ชุดเทสต์ที่เกี่ยวข้อง: 25 ผ่าน, 10 ข้าม, 0 ล้มเหลว


### ผลการดำเนินการ Group 5: ภาษี / WHT / PEAK / ใบแทนใบเสร็จ / ใบสำคัญจ่าย (Tax & Accounting)
- **ไฟล์ที่ลบออกถาวร (`git rm`):**
  - `webai/peak_service.py` (ระบบเชื่อมต่อ API บัญชี PEAK)
  - `webai/payment_voucher_service.py` (ระบบสร้างแบบฟอร์ม PDF ใบแทนใบเสร็จ / ใบสำคัญจ่าย)
  - `webai/templates/tax_expense_dashboard.html` (เทมเพลตแดชบอร์ดภาษีหัก ณ ที่จ่าย)
- **ไฟล์ที่ตัดการเรียกใช้/แก้ไข:**
  - `webai/routes/admin.py`: ตัด `import peak_service`, เส้นทาง `/api/peak/settings`, `/api/reconciliation/fetch-peak`, และ `/api/dashboard/create-payment-voucher`
  - `webai/routes/features.py`: ตัดเส้นทาง `/api/wht/summary`, `/api/wht/pdf`, `/api/receipt-replacement/scan`
  - `webai/routes/misc.py`: ตัดเส้นทาง `/dashboard` ที่ render แดชบอร์ดภาษี
  - `webai/routes/line_webhook.py`: ตัดการพึ่งพา `payment_voucher_service` สำหรับ Form 50 โดยคงระบบบันทึกรายจ่ายลง Google Sheets ตามขอบเขตปริญญานิพนธ์
  - `webai/templates/index.html`: ลบ `<section id="view-receipt-replacement">`, `<section id="view-wht">`, ปุ่ม `#nav-wht`, `#nav-receipt-replacement`, และปุ่มในเมนูมือถือ
  - `webai/tools/scan_all_class_methods.py`: ตัดโมดูล `payment_voucher_service` และ `peak_service`
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - ชุดเทสต์ที่เกี่ยวข้อง: 16 ผ่าน, 1 ข้าม, 0 ล้มเหลว


### ผลการดำเนินการ Group 6: แพ็กเกจและการชำระเงิน (Billing & Plans)
- **ไฟล์ที่ลบออกถาวร (`git rm`):**
  - `webai/billing.py` (ระบบจัดการแพ็กเกจและการคิดเงิน)
  - `webai/payment.py` (ระบบเชื่อมต่อการชำระเงินผ่าน Stripe และ PromptPay)
  - `webai/db/billing.py` (โมเดลฐานข้อมูลบิลลิ่งและโควตา)
  - `webai/templates/pricing.html` (หน้าตารางราคาและแพ็กเกจ)
  - `webai/static/js/plans-modal.js` (โมดอลและตัวเลือกแพ็กเกจ)
  - `webai/static/js/billing.js` (สคริปต์หน้าจัดการบิลลิ่ง)
  - `webai/tests/test_stripe_flow.py` (ชุดทดสอบ Stripe webhook)
  - `webai/tools/upgrade_org.py` (เครื่องมืออัปเกรดแพ็กเกจ CLI)
- **ไฟล์ที่ตัดการเรียกใช้/แก้ไข:**
  - `webai/routes/admin.py`: ตัด `/billing`, `/api/billing/*`, `/plan`, decorators `@billing.require_*`, และการจำกัดโควตาสมาชิก
  - `webai/routes/auth.py`: ตัดการตรวจฟีเจอร์แพ็กเกจ, โควตาสมาชิก `max_users`, และคงสิทธิ์อนุญาตทุกอย่างเสมอ
  - `webai/routes/chat.py`, `features.py`, `file_upload.py`, `line_webhook.py`, `quotation_crm.py`: แทนที่การจำกัดโควตาการใช้งานด้วยสิทธิ์ผ่านเสมอ (`(True, 0, 999999)`)
  - `webai/routes/misc.py`: ตัดเส้นทาง `/pricing`, กำหนดสถานะ `org_plan` เป็น `unlimited`
  - `webai/routes/shared.py`: ย้ายฟังก์ชัน `_get_line_token()` สำหรับส่งข้อความแจ้งเตือนและรีเซ็ตรหัสผ่านทาง LINE มาไว้ที่นี่
  - `webai/app_server.py`: ตัด `init_billing_tables()` และการตรวจ Stripe test mode
  - `webai/db/__init__.py`, `db/orgs.py`: ตัดการเชื่อมโยงกับ `db.billing`
  - `webai/templates/index.html`: ลบ `<section id="view-plan">`, ปุ่ม `#nav-plan`, `#nav-plan-mobile`, แท็ก script `billing.js`/`plans-modal.js`, ป้าย `PRO`, และคลาส `nav-item-locked`
  - `webai/tests/`: ปรับปรุง `test_hardening.py`, `test_scenario_d_error_resilience.py`, `test_forgot_password_single_otp.py` ให้ทำงานได้สมบูรณ์โดยไม่ต้องพึ่งพาโมดูลบิลลิ่ง
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - ชุดเทสต์ที่เกี่ยวข้อง: 20 ผ่าน, 7 ข้าม, 0 ล้มเหลว


### ผลการดำเนินการ Group 7: Multi-tenant (Single Org Strategy A)
- **ไฟล์ที่ลบออกถาวร (`git rm`):**
  - `webai/templates/signup.html` (หน้าลงทะเบียนสร้างองค์กรใหม่)
  - `webai/templates/join_org.html` (หน้าเข้าร่วมองค์กร)
  - `webai/templates/onboarding.html` (หน้าเริ่มต้นตั้งค่าองค์กรและชำระเงิน)
  - `webai/templates/superadmin.html` (คอนโซลจัดการหลายองค์กร Superadmin)
- **ไฟล์ที่ตัดการเรียกใช้/แก้ไข:**
  - `webai/routes/shared.py`: กำหนด `DEFAULT_ORG_ID = 1` ("บริษัท ฮาร์ทวอมมิ่ง จำกัด") เป็นค่าคงที่ตามกลยุทธ์ระยะ A ทำให้ `get_current_org_id()` และ `_set_session_org()` คืนค่าและบันทึกลง session เป็น `1` เสมอ โดยโครงสร้างคอลัมน์ `org_id` ในฐานข้อมูลยังคงอยู่ตามเกณฑ์ของระยะ A
  - `webai/routes/admin.py`: ตัดเส้นทาง `/superadmin` และ `/api/superadmin/*` (35 routes) ทั้งหมด
  - `webai/routes/auth.py`: ตัดเส้นทาง `/signup`, `/onboarding`, `/join-org`, `/api/org/create-for-user`, `/api/org/signup`, `/api/org/switch`
  - `webai/templates/index.html`: ลบ `<section id="view-super-admin">`, ปุ่ม `#nav-super-admin`, และปุ่มในเมนูมือถือ
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - ชุดเทสต์ที่เกี่ยวข้อง: 9 ผ่าน, 0 ล้มเหลว


### ผลการดำเนินการ Group 8: ฐานข้อมูล (DB Schema Cleanup & Standalone Tool - ขั้นที่ 5)
- **การปฏิบัติตามแผน §5:**
  - ไม่ทำ automatic DROP migration บนฐานข้อมูลเดิมเด็ดขาด เพื่อป้องกันความเสียหายเมื่อนำโค้ดไปรันกับฐานข้อมูลเดิม
  - สร้างเครื่องมือแยก `webai/tools/drop_out_of_scope_tables.py` สำหรับผู้ดูแลระบบที่ต้องการเคลียร์ตารางนอกขอบเขตจริง:
    - ต้องระบุแฟล็ก `--confirm` ชัดเจนจึงจะทำงาน
    - สำรองฐานข้อมูลอัตโนมัติก่อน DROP เป็นไฟล์ `<db_path>.backup_<timestamp>` เสมอ
    - ดำเนินการลบเฉพาะ 20 ตารางนอกขอบเขตที่ยืนยันแล้ว (`posts`, `comments`, `likes`, `polls`, `chat_rooms`, `room_members`, `room_messages`, `group_messages`, `private_messages`, `wiki_pages`, `kanban_columns`, `kanban_cards`, `meeting_notes`, `lunch_places`, `stripe_processed_events` ฯลฯ)
  - ปรับปรุง `webai/db/users.py`: ป้องกันการเกิด `sqlite3.OperationalError` เมื่อตารางภายนอกที่ถูกตัดออกไม่มีอยู่ในฐานข้อมูล (เช่น ใน `add_user`, `admin_delete_user_complete`, `get_usage_dashboard_data`, `global_search`)
  - ปรับปรุง `webai/db/migrations.py`: ป้องกันไม่ให้ index บนตารางที่ไม่มีอยู่ทำให้เกิดข้อผิดพลาดในการรัน migration
  - ปรับปรุง `webai/tests/test_fresh_db_migrations.py`: เพิ่มเทสต์ตรวจรับทั้งแบบ dry-run และ confirmed execution ตรวจสอบการคงอยู่ของตารางในเล่ม และการสร้างไฟล์ backup
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - ชุดเทสต์ที่เกี่ยวข้อง (`tests/test_fresh_db_migrations.py`): 2 ผ่าน, 0 ล้มเหลว


### ผลการดำเนินการ Group 9: เก็บกวาด (Pruning & Config Cleanup - ขั้นที่ 6)
- **ไฟล์ที่ลบออกถาวร (`git rm`):**
  - `.claude/settings.local.json` (ลบไฟล์การตั้งค่าที่มี path ชี้ไปยังโปรเจคหลัก เพื่อป้องกัน agent เข้าถึงโปรเจคหลักโดยไม่ตั้งใจ)
- **ไฟล์ที่ตัดการเรียกใช้/แก้ไข:**
  - `webai/requirements.txt`: ลบ dependencies ที่ไม่ได้ใช้งานตามขอบเขต (`stripe==15.2.0`, `edge-tts>=7.3.1`)
  - `webai/.env.example`: ตัดหมวดหมู่ `STRIPE` (ระบบชำระเงิน) และคอนฟิก TURN server ที่อยู่นอกขอบเขตออกทั้งหมด
  - `COMPANY_HANDOVER_MANUAL.md`: ตัดหัวข้อการตั้งค่า Stripe และตัวแปรชำระเงินออก
  - `webai/README.md`: อัปเดตโครงสร้างไดเรกทอรี ตัดการอ้างอิงถึงโมดูล `social.py`
- **ผลการตรวจรับประจำกลุ่ม:**
  - แอปพลิเคชันบูตผ่านบนพอร์ต 5105 (`/health` HTTP 200 บน ephemeral database)
  - รันชุดเทสต์ smoke test ผ่านทั้งหมด
