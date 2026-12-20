# -*- coding: utf-8 -*-
"""
Features Blueprint — Quotation/Invoice, CRM, WHT Certificate, Meeting Notes
"""
from flask import Blueprint, request, jsonify, session, send_file
import os, io, json, logging
from datetime import datetime, date

import database
from routes.shared import login_required, _limiter, get_current_org_id
import database as _db_ref  # alias to avoid shadowing in helpers below


def _is_org_admin_or_creator(org_id, record_created_by: str) -> bool:
    """Returns True if current user is org admin OR the record creator."""
    me = session.get("user", "")
    if me == record_created_by:
        return True
    if session.get("role") == "admin":
        return True
    return _db_ref.is_org_admin(org_id, me)

logger = logging.getLogger("OrgChatAI.Features")
features_bp = Blueprint('features', __name__)


def _org() -> int | None:
    return get_current_org_id()


def _user() -> str:
    return session.get("user", "")


def _setup_pdf_fonts(pdf):
    """Register Thai Unicode font (Tahoma) so FPDF can render Thai characters without crashing."""
    font_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "fonts")
    tahoma = os.path.join(font_dir, "tahoma.ttf")
    tahomabd = os.path.join(font_dir, "tahomabd.ttf")

    if not os.path.exists(tahoma):
        tahoma = "C:/Windows/Fonts/tahoma.ttf"
    if not os.path.exists(tahomabd):
        tahomabd = "C:/Windows/Fonts/tahomabd.ttf"

    if os.path.exists(tahoma):
        pdf.add_font("ThaiFont", "", tahoma)
        pdf.add_font("ThaiFont", "B", tahomabd if os.path.exists(tahomabd) else tahoma)
        return "ThaiFont"
    return "Helvetica"


# ══════════════════════════════════════════════════════════════
# QUOTATION / INVOICE
# ══════════════════════════════════════════════════════════════

@features_bp.route("/api/quotations", methods=["GET"])
@login_required
def quotation_list():
    org_id = _org()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    status = request.args.get("status")
    type_  = request.args.get("type")
    rows = database.quotation_list(org_id, status=status, type_=type_)
    return jsonify({"ok": True, "quotations": rows})


@features_bp.route("/api/quotations", methods=["POST"])
@login_required
@_limiter.limit("30 per minute")
def quotation_create():
    org_id = _org()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    data = request.get_json(force=True) or {}
    data["created_by"] = _user()
    if not data.get("customer_name"):
        return jsonify({"ok": False, "error": "กรุณากรอกชื่อลูกค้า"}), 400
    qid = database.quotation_create(org_id, data)
    q = database.quotation_get(qid, org_id)
    database.log_event(f"Quotation created: {q['quotation_no']}", user=_user(), org_id=org_id)
    return jsonify({"ok": True, "id": qid, "quotation": q})


@features_bp.route("/api/quotations/<int:qid>", methods=["GET"])
@login_required
def quotation_get(qid):
    org_id = _org()
    q = database.quotation_get(qid, org_id)
    if not q:
        return jsonify({"ok": False, "error": "ไม่พบ quotation"}), 404
    return jsonify({"ok": True, "quotation": q})


@features_bp.route("/api/quotations/<int:qid>", methods=["PUT"])
@login_required
def quotation_update(qid):
    org_id = _org()
    data = request.get_json(force=True) or {}
    ok = database.quotation_update(qid, org_id, data)
    if not ok:
        return jsonify({"ok": False, "error": "ไม่พบ quotation หรือไม่มีสิทธิ์"}), 404
    return jsonify({"ok": True})


@features_bp.route("/api/quotations/<int:qid>", methods=["DELETE"])
@login_required
def quotation_delete(qid):
    org_id = _org()
    record = database.quotation_get(qid, org_id)
    if not record:
        return jsonify({"ok": False, "error": "ไม่พบเอกสาร"}), 404
    if not _is_org_admin_or_creator(org_id, record.get("created_by", "")):
        return jsonify({"ok": False, "error": "เฉพาะผู้สร้างหรือ Admin องค์กรเท่านั้นที่ลบได้"}), 403
    ok = database.quotation_delete(qid, org_id)
    return jsonify({"ok": ok})


@features_bp.route("/api/quotations/<int:qid>/status", methods=["POST"])
@login_required
def quotation_status(qid):
    org_id = _org()
    data = request.get_json(force=True) or {}
    status = data.get("status", "")
    valid = ["draft", "sent", "approved", "rejected", "paid"]
    if status not in valid:
        return jsonify({"ok": False, "error": f"status ต้องเป็น {valid}"}), 400
    ok = database.quotation_set_status(qid, org_id, status)
    if ok:
        database.log_event(f"Quotation #{qid} status → {status}", user=_user(), org_id=org_id)
    return jsonify({"ok": ok})


@features_bp.route("/api/quotations/<int:qid>/pdf", methods=["GET"])
@login_required
def quotation_pdf(qid):
    """Generate PDF for quotation/invoice"""
    org_id = _org()
    q = database.quotation_get(qid, org_id)
    if not q:
        return jsonify({"ok": False, "error": "ไม่พบ quotation"}), 404

    try:
        from fpdf import FPDF
        pdf = FPDF()
        font_name = _setup_pdf_fonts(pdf)
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)

        # Header
        type_label = "ใบแจ้งหนี้ (INVOICE)" if q.get("type") == "invoice" else "ใบเสนอราคา (QUOTATION)"
        org_profile = database.get_org_profile(org_id) or {}
        org_name = org_profile.get("business_name_th") or org_profile.get("business_name_en") or "บริษัท"

        pdf.set_font(font_name, "B", 16)
        pdf.cell(0, 10, type_label, ln=True, align="C")
        pdf.set_font(font_name, "", 10)
        pdf.cell(0, 6, org_name, ln=True, align="C")
        pdf.ln(4)

        # Quotation info
        pdf.set_font(font_name, "B", 10)
        pdf.cell(95, 6, f"เลขที่: {q['quotation_no']}", ln=False)
        pdf.cell(95, 6, f"วันที่: {q.get('created_at','')[:10]}", ln=True)
        if q.get("valid_until"):
            pdf.cell(95, 6, "", ln=False)
            pdf.cell(95, 6, f"ใช้ได้ถึง: {q['valid_until']}", ln=True)
        pdf.ln(4)

        # Customer
        pdf.set_font(font_name, "B", 10)
        pdf.cell(0, 6, "ข้อมูลลูกค้า:", ln=True)
        pdf.set_font(font_name, "", 9)
        pdf.cell(0, 5, f"ชื่อ: {q.get('customer_name','')} {q.get('customer_company','')}", ln=True)
        if q.get("customer_tax_id"):
            pdf.cell(0, 5, f"เลขประจำตัวผู้เสียภาษี: {q['customer_tax_id']}", ln=True)
        if q.get("customer_address"):
            pdf.multi_cell(0, 5, f"ที่อยู่: {q['customer_address']}")
        pdf.ln(4)

        # Items table
        pdf.set_font(font_name, "B", 9)
        col_w = [80, 20, 25, 30, 35]
        headers = ["รายการ", "จำนวน", "หน่วย", "ราคา/หน่วย", "รวม"]
        for i, h in enumerate(headers):
            pdf.cell(col_w[i], 7, h, border=1, align="C")
        pdf.ln()

        pdf.set_font(font_name, "", 9)
        for item in q.get("items", []):
            name  = str(item.get("name", ""))[:40]
            qty   = item.get("qty", 1)
            unit  = str(item.get("unit", ""))
            price = float(item.get("price", 0))
            total = qty * price
            pdf.cell(col_w[0], 6, name, border=1)
            pdf.cell(col_w[1], 6, str(qty), border=1, align="C")
            pdf.cell(col_w[2], 6, unit, border=1, align="C")
            pdf.cell(col_w[3], 6, f"{price:,.2f}", border=1, align="R")
            pdf.cell(col_w[4], 6, f"{total:,.2f}", border=1, align="R")
            pdf.ln()

        pdf.ln(3)
        # Summary
        def sum_row(label, value, bold=False):
            pdf.set_font(font_name, "B" if bold else "", 9)
            pdf.cell(155, 6, label, align="R")
            pdf.cell(35, 6, f"{value:,.2f}", align="R", border=1)
            pdf.ln()

        sum_row("ยอดรวมก่อนภาษี:", q.get("subtotal", 0))
        if q.get("discount", 0):
            sum_row(f"ส่วนลด:", -q["discount"])
        if q.get("vat_rate", 0):
            sum_row(f"ภาษีมูลค่าเพิ่ม {q['vat_rate']}%:", q.get("vat_amount", 0))
        if q.get("wht_rate", 0):
            sum_row(f"หัก ณ ที่จ่าย {q['wht_rate']}%:", -q.get("wht_amount", 0))
        sum_row("ยอดชำระสุทธิ:", q.get("total", 0), bold=True)

        if q.get("notes"):
            pdf.ln(4)
            pdf.set_font(font_name, "B", 9)
            pdf.cell(0, 5, "หมายเหตุ:", ln=True)
            pdf.set_font(font_name, "", 9)
            pdf.multi_cell(0, 5, q["notes"])

        buf = io.BytesIO(pdf.output())
        fname = f"{q['quotation_no']}.pdf"
        return send_file(buf, mimetype="application/pdf",
                         as_attachment=True, download_name=fname)
    except Exception as e:
        logger.error(f"[QuotationPDF] {e}", exc_info=True)
        return jsonify({"ok": False, "error": "สร้าง PDF ไม่สำเร็จ"}), 500


# ══════════════════════════════════════════════════════════════
# CRM
# ══════════════════════════════════════════════════════════════

@features_bp.route("/api/crm/customers", methods=["GET"])
@login_required
def crm_customers_list():
    org_id = _org()
    q = request.args.get("q", "")
    rows = database.crm_customer_list(org_id, q=q)
    return jsonify({"ok": True, "customers": rows})


@features_bp.route("/api/crm/customers", methods=["POST"])
@login_required
@_limiter.limit("30 per minute")
def crm_customers_create():
    org_id = _org()
    data = request.get_json(force=True) or {}
    if not data.get("name"):
        return jsonify({"ok": False, "error": "กรุณากรอกชื่อลูกค้า"}), 400
    data["created_by"] = _user()
    cid = database.crm_customer_create(org_id, data)
    return jsonify({"ok": True, "id": cid})


@features_bp.route("/api/crm/customers/<int:cid>", methods=["GET"])
@login_required
def crm_customers_get(cid):
    org_id = _org()
    c = database.crm_customer_get(cid, org_id)
    if not c:
        return jsonify({"ok": False, "error": "ไม่พบลูกค้า"}), 404
    deals = database.crm_deal_list(org_id, customer_id=cid)
    activities = database.crm_activities_get(org_id, customer_id=cid)
    return jsonify({"ok": True, "customer": c, "deals": deals, "activities": activities})


@features_bp.route("/api/crm/customers/<int:cid>", methods=["PUT"])
@login_required
def crm_customers_update(cid):
    org_id = _org()
    data = request.get_json(force=True) or {}
    name = (data.get('name') or '').strip()
    if not name:
        return jsonify({"ok": False, "error": "กรุณาระบุชื่อลูกค้า"}), 400
    ok = database.crm_customer_update(cid, org_id, data)
    return jsonify({"ok": ok})


@features_bp.route("/api/crm/customers/<int:cid>", methods=["DELETE"])
@login_required
def crm_customers_delete(cid):
    org_id = _org()
    record = database.crm_customer_get(cid, org_id)
    if not record:
        return jsonify({"ok": False, "error": "ไม่พบข้อมูล"}), 404
    if not _is_org_admin_or_creator(org_id, record.get("created_by", "")):
        return jsonify({"ok": False, "error": "เฉพาะผู้สร้างหรือ Admin องค์กรเท่านั้นที่ลบได้"}), 403
    ok = database.crm_customer_delete(cid, org_id)
    return jsonify({"ok": ok})


@features_bp.route("/api/crm/deals", methods=["GET"])
@login_required
def crm_deals_list():
    org_id = _org()
    stage = request.args.get("stage")
    cid   = request.args.get("customer_id", type=int)
    rows  = database.crm_deal_list(org_id, customer_id=cid, stage=stage)
    return jsonify({"ok": True, "deals": rows})


@features_bp.route("/api/crm/deals", methods=["POST"])
@login_required
@_limiter.limit("30 per minute")
def crm_deals_create():
    org_id = _org()
    data = request.get_json(force=True) or {}
    if not data.get("title"):
        return jsonify({"ok": False, "error": "กรุณากรอกชื่อ deal"}), 400
    data["created_by"] = _user()
    did = database.crm_deal_create(org_id, data)
    return jsonify({"ok": True, "id": did})


@features_bp.route("/api/crm/deals/<int:did>", methods=["PUT"])
@login_required
def crm_deals_update(did):
    org_id = _org()
    data = request.get_json(force=True) or {}
    ok = database.crm_deal_update(did, org_id, data)
    return jsonify({"ok": ok})


@features_bp.route("/api/crm/deals/<int:did>", methods=["DELETE"])
@login_required
def crm_deals_delete(did):
    org_id = _org()
    if not _is_org_admin_or_creator(org_id, "__nobody__"):
        return jsonify({"ok": False, "error": "เฉพาะ Admin องค์กรเท่านั้นที่ลบ Deal ได้"}), 403
    ok = database.crm_deal_delete(did, org_id)
    return jsonify({"ok": ok})


@features_bp.route("/api/crm/activities", methods=["POST"])
@login_required
def crm_activity_add():
    org_id = _org()
    data = request.get_json(force=True) or {}
    if not data.get("content"):
        return jsonify({"ok": False, "error": "กรุณากรอกเนื้อหา"}), 400
    data["created_by"] = _user()
    aid = database.crm_activity_add(org_id, data)
    return jsonify({"ok": True, "id": aid})


# ══════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════
# GOOGLE SHEETS INTERACTIVE VIEW & EDITOR
# ══════════════════════════════════════════════════════════════

@features_bp.route("/api/sheets/tabs", methods=["GET"])
@login_required
def get_sheets_tabs():
    org_id = _org()
    user = _user()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
        
    from google_drive_service import google_manager
    with google_manager.secure_context(username=user, org_id=org_id):
        if not google_manager.sheets_service or not google_manager.spreadsheet_id:
            return jsonify({"ok": False, "error": "ไม่ได้ตั้งค่า Google Sheets หรือไม่มีสิทธิ์เข้าถึงค่ะ"}), 404
        try:
            spreadsheet = google_manager.sheets_service.spreadsheets().get(
                spreadsheetId=google_manager.spreadsheet_id
            ).execute()
            tabs = [s['properties']['title'] for s in spreadsheet.get('sheets', [])]
            return jsonify({"ok": True, "tabs": tabs, "spreadsheet_url": f"https://docs.google.com/spreadsheets/d/{google_manager.spreadsheet_id}/edit"})
        except Exception as e:
            return jsonify({"ok": False, "error": f"เกิดข้อผิดพลาดในการโหลดข้อมูลแท็บ: {str(e)}"}), 500


@features_bp.route("/api/sheets/data", methods=["GET"])
@login_required
def get_sheets_data():
    org_id = _org()
    user = _user()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    tab_name = request.args.get("tab_name", "").strip()
    if not tab_name:
        return jsonify({"ok": False, "error": "กรุณาระบุชื่อแท็บ"}), 400
        
    from google_drive_service import google_manager
    with google_manager.secure_context(username=user, org_id=org_id):
        if not google_manager.sheets_service or not google_manager.spreadsheet_id:
            return jsonify({"ok": False, "error": "ไม่ได้ตั้งค่า Google Sheets หรือไม่มีสิทธิ์เข้าถึงค่ะ"}), 404
        try:
            res = google_manager.sheets_service.spreadsheets().values().get(
                spreadsheetId=google_manager.spreadsheet_id,
                range=f"'{tab_name}'!A1:Z1000"
            ).execute()
            values = res.get("values", [])
            return jsonify({"ok": True, "values": values})
        except Exception as e:
            return jsonify({"ok": False, "error": f"เกิดข้อผิดพลาดในการอ่านข้อมูลสเปรดชีต: {str(e)}"}), 500


@features_bp.route("/api/sheets/update-cell", methods=["POST"])
@login_required
def update_sheets_cell():
    org_id = _org()
    user = _user()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    data = request.get_json(force=True) or {}
    tab_name = data.get("tab_name", "").strip()
    cell_range = data.get("cell_range", "").strip()
    value = data.get("value")
    
    if not tab_name or not cell_range:
        return jsonify({"ok": False, "error": "พารามิเตอร์ไม่ครบถ้วน"}), 400
        
    from google_drive_service import google_manager
    with google_manager.secure_context(username=user, org_id=org_id):
        if not google_manager.sheets_service or not google_manager.spreadsheet_id:
            return jsonify({"ok": False, "error": "ไม่ได้ตั้งค่า Google Sheets หรือไม่มีสิทธิ์เข้าถึงค่ะ"}), 404
        try:
            google_manager.sheets_service.spreadsheets().values().update(
                spreadsheetId=google_manager.spreadsheet_id,
                range=f"'{tab_name}'!{cell_range}",
                valueInputOption="USER_ENTERED",
                body={"values": [[value]]}
            ).execute()
            database.log_event(f"Updated Google Sheet cell '{tab_name}'!{cell_range} to '{value}'", user=user, org_id=org_id)
            return jsonify({"ok": True})
        except Exception as e:
            return jsonify({"ok": False, "error": f"เกิดข้อผิดพลาดในการบันทึกข้อมูล: {str(e)}"}), 500


@features_bp.route("/api/sheets/add-row", methods=["POST"])
@login_required
def add_sheets_row():
    org_id = _org()
    user = _user()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    data = request.get_json(force=True) or {}
    tab_name = data.get("tab_name", "").strip()
    
    if not tab_name:
        return jsonify({"ok": False, "error": "กรุณาระบุชื่อแท็บ"}), 400
        
    from google_drive_service import google_manager
    with google_manager.secure_context(username=user, org_id=org_id):
        if not google_manager.sheets_service or not google_manager.spreadsheet_id:
            return jsonify({"ok": False, "error": "ไม่ได้ตั้งค่า Google Sheets หรือไม่มีสิทธิ์เข้าถึงค่ะ"}), 404
        try:
            res = google_manager.sheets_service.spreadsheets().values().get(
                spreadsheetId=google_manager.spreadsheet_id,
                range=f"'{tab_name}'!A1:Z1"
            ).execute()
            headers = res.get("values", [[]])[0]
            col_count = max(len(headers), 1)
            empty_row = [""] * col_count
            
            google_manager.sheets_service.spreadsheets().values().append(
                spreadsheetId=google_manager.spreadsheet_id,
                range=f"'{tab_name}'!A1",
                valueInputOption="USER_ENTERED",
                insertDataOption="INSERT_ROWS",
                body={"values": [empty_row]}
            ).execute()
            database.log_event(f"Added empty row to Google Sheet '{tab_name}'", user=user, org_id=org_id)
            return jsonify({"ok": True})
        except Exception as e:
            return jsonify({"ok": False, "error": f"เกิดข้อผิดพลาดในการเพิ่มแถว: {str(e)}"}), 500


@features_bp.route("/api/reply-assistant/generate", methods=["POST"])
@login_required
def reply_assistant_generate():
    org_id = _org()
    if not org_id:
        return jsonify({"ok": False, "error": "ไม่พบองค์กร"}), 403
    
    data = request.get_json() or {}
    query = data.get("query", "").strip()
    tone = data.get("tone", "formal").strip()
    file_id = data.get("file_id", "").strip()
    
    if not query:
        return jsonify({"ok": False, "error": "กรุณาระบุคำถามหรือข้อความของลูกค้า"}), 400
        
    where_filter = {"organization_id": org_id}
    if file_id:
        where_filter["file_id"] = file_id
        
    import rag_engine
    context, sources = rag_engine.retrieve_context(query, where=where_filter)
    
    tone_prompts = {
        "friendly": "ใช้ภาษาที่เป็นกันเอง น่ารัก สุภาพ มีความกระตือรือร้น ใส่ใจ อ่อนน้อมถ่อมตน อาจใช้คำหางเสียงปนความน่ารักบ้าง เช่น ค่ะ/นะคะ/ได้เลยค่ะพี่",
        "formal": "ใช้ภาษาทางการ สุภาพ สุขุม มีระดับ มีความน่าเชื่อถือแบบมืออาชีพ เขียนสะกดถูกต้องชัดเจน ใช้สรรพนามเรียกผู้ติดต่อว่าคุณลูกค้า/คุณ และลงท้ายสุภาพเสมอ",
        "sales": "เน้นภาษาที่โน้มน้าวใจ (Persuasive) ดึงดูดความสนใจ นำเสนอจุดเด่นของบริการ/สินค้า กระตุ้นการตัดสินใจซื้ออย่างเร่งด่วน (Urgency) เช่น เสนอสิทธิพิเศษจำนวนจำกัดหรือคูปอง และลงท้ายด้วยคำถามปลายเปิดเพื่อปิดการขาย",
        "concise": "ใช้ภาษาที่สั้น กระชับ ตรงประเด็น ตอบตรงคำถามทันทีโดยไม่มีคำฟุ่มเฟือย เหมาะสำหรับการบริการลูกค้าที่ต้องการความรวดเร็วสูงสุด"
    }
    selected_tone_prompt = tone_prompts.get(tone, tone_prompts["formal"])
    
    prompt = f"""คุณคือผู้ช่วยร่างข้อความตอบกลับลูกค้าอัจฉริยะ (AI Customer Support Draft Generator)
หน้าที่ของคุณคือร่างข้อความตอบกลับข้อความสอบถามของลูกค้า โดยอ้างอิงข้อมูลจาก 'คลังความรู้ที่กำหนดให้' ด้านล่างนี้เท่านั้น

[ข้อมูลอ้างอิงจากคลังความรู้]:
{context if context else 'ไม่มีข้อมูลเฉพาะเจาะจงในคลังความรู้ กรุณาตอบโดยใช้ความรู้ทั่วไปของธุรกิจ'}

[โทนและสไตล์การเขียน]:
{selected_tone_prompt}

[ข้อความสอบถามของลูกค้า]:
"{query}"

---
ให้ตอบกลับในรูปแบบ JSON วัตถุเดียวเท่านั้น ห้ามมีคำอธิบายเพิ่มเติมภายนอก JSON:
{{
  "draft": "ข้อความร่างตอบกลับภาษาไทยที่เขียนเสร็จสมบูรณ์พร้อมคัดลอกไปส่งให้ลูกค้า",
  "tips": "💡 คำแนะนำ/ข้อคิดเห็นเพิ่มเติมสำหรับพนักงานในการคุยกับเคสนี้เพื่อช่วยปิดการขายหรือดูแลความรู้สึกของลูกค้า (ความยาวประมาณ 1-2 บรรทัด)"
}}"""

    try:
        import ai_providers
        response_text = ai_providers.generate_response(prompt)
        
        clean_json = response_text.strip()
        if clean_json.startswith("```json"):
            clean_json = clean_json[7:]
        if clean_json.endswith("```"):
            clean_json = clean_json[:-3]
        clean_json = clean_json.strip()
        
        parsed = json.loads(clean_json)
        return jsonify({
            "ok": True,
            "draft": parsed.get("draft", ""),
            "tips": parsed.get("tips", "")
        })
    except Exception as e:
        logger.error(f"[Reply Assistant Generate] {e}", exc_info=True)
        try:
            fallback_prompt = f"""ร่างข้อความตอบกลับลูกค้าจากคำถาม: "{query}" 
อ้างอิงข้อมูล: {context} 
สไตล์: {selected_tone_prompt}"""
            fallback_resp = ai_providers.generate_response(fallback_prompt)
            return jsonify({
                "ok": True,
                "draft": fallback_resp,
                "tips": "💡 แนะนำให้พนักงานตรวจสอบความถูกต้องและเสนอบริการที่ตรงความต้องการของลูกค้าเพิ่มเติมค่ะ"
            })
        except Exception as fallback_e:
            return jsonify({"ok": False, "error": f"เกิดข้อผิดพลาดในการประมวลผลของ AI: {str(fallback_e)}"}), 500



