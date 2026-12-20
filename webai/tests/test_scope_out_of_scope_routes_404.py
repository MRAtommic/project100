# -*- coding: utf-8 -*-
"""
test_scope_out_of_scope_routes_404.py — Verification test ensuring all out-of-scope,
multi-tenant, and dangerous routes return HTTP 404 across authentication states.
"""

import os, tempfile
import pytest

@pytest.fixture
def client():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_db = os.path.join(tmpdir, "routes_test.db")
        os.environ["DB_PATH"] = test_db
        os.environ["TESTING"] = "1"
        os.environ["SCOPE_MODE"] = "thesis"
        os.environ["VECTOR_BACKEND"] = "python"
        
        import database
        database.init_db()
        database.admin_create_user("admin", "AdminPass123!", role="admin")
        database.admin_create_user("user", "UserPass123!", role="user")
        
        from app_server import app
        app.config["TESTING"] = True
        with app.test_client() as c:
            yield c

def test_out_of_scope_routes_return_404(client):
    target_routes = [
        ("POST", "/api/org/signup"),
        ("POST", "/api/org/create-for-user"),
        ("POST", "/api/org/switch/1"),
        ("POST", "/api/org/join-via-invite"),
        ("POST", "/api/org/join-by-token"),
        ("POST", "/api/org/invite-token"),
        ("GET", "/api/org/invite-token/info"),
        ("GET", "/admin/super"),
        ("GET", "/api/dashboard/wht-monthly-report"),
        ("GET", "/api/dashboard/wht-export"),
        ("GET", "/uploads/social_feed/test.png"),
        ("GET", "/uploads/receipts_backup/test.png"),
        ("GET", "/uploads/dm_chat/test.png"),
        ("GET", "/uploads/group_chat/test.png"),
        ("GET", "/api/chat/users"),
        ("POST", "/api/chat/typing"),
        ("GET", "/api/auth/google/debug-uri"),
        ("GET", "/api/debug/routes"),
        ("POST", "/api/wipe"),
        ("POST", "/api/set_key"),
        ("POST", "/api/prune"),
        ("POST", "/api/feedback"),
    ]
    
    # 1. Anonymous
    for method, path in target_routes:
        if method == "GET":
            res = client.get(path)
        else:
            res = client.post(path, json={})
        assert res.status_code == 404, f"Anonymous {method} {path} should be 404, got {res.status_code}"
    
    # 2. Admin
    csrf_token = client.get("/api/csrf-token").get_json().get("csrf_token")
    headers = {"X-CSRF-Token": csrf_token}
    with client.session_transaction() as sess:
        sess["user"] = "admin"
        sess["role"] = "admin"
        sess["org_id"] = 1
        sess["org_role"] = "admin"
        
    for method, path in target_routes:
        if method == "GET":
            res = client.get(path, headers=headers)
        else:
            res = client.post(path, json={}, headers=headers)
        assert res.status_code == 404, f"Admin {method} {path} should be 404, got {res.status_code}"
