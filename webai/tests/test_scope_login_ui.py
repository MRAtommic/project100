# -*- coding: utf-8 -*-
"""
test_scope_login_ui.py — Verification test ensuring login view strictly aligns with
single-organization thesis scope (no self-service signup link, button says 'เข้าสู่ระบบ').
"""

from pathlib import Path

def test_login_ui_no_signup_link():
    index_path = Path(__file__).parent.parent / "templates" / "index.html"
    assert index_path.exists(), "index.html must exist"
    
    content = index_path.read_text(encoding="utf-8")
    
    # 1. No /signup link in index.html
    assert 'href="/signup"' not in content, "href='/signup' link must not exist in login UI"
    assert "สมัครใช้งานฟรี" not in content, "'สมัครใช้งานฟรี' text must not exist in login UI"
    
    # 2. Login button text is clean
    assert "เข้าสู่ระบบ ไปทำงานกันเลย!" not in content, "AI-generated slogan 'ไปทำงานกันเลย!' must be removed"
    assert "เข้าสู่ระบบ" in content, "Button must have clean 'เข้าสู่ระบบ' label"
