# -*- coding: utf-8 -*-
"""
test_scope_presence_status_unauthenticated.py — Verification test ensuring unauthenticated
page visits do not trigger /api/users/status calls that pollute browser console with 401 errors.
"""

from pathlib import Path

def test_fetch_user_status_unauthenticated_guard():
    js_path = Path(__file__).parent.parent / "static" / "js" / "chat.js"
    assert js_path.exists(), "chat.js must exist"
    
    content = js_path.read_text(encoding="utf-8")
    
    assert "async function fetchUserStatusMap()" in content
    assert "if (!state.user && !state.username) return;" in content, (
        "fetchUserStatusMap must have early exit when unauthenticated"
    )
