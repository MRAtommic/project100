# -*- coding: utf-8 -*-
"""
test_scope_single_org_name.py — Verification test ensuring default seeded organization is
strictly named 'บริษัท ฮาร์ทวอมมิ่ง จำกัด' as required by thesis scope.
"""

import os, sqlite3, tempfile
import database

def test_default_seeded_organization_name():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_db = os.path.join(tmpdir, "org_test.db")
        os.environ["DB_PATH"] = test_db
        os.environ["TESTING"] = "1"
        
        database.init_db()
        
        conn = sqlite3.connect(test_db)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM organizations WHERE id = 1")
        row = cursor.fetchone()
        conn.close()
        
        assert row is not None, "Organization with id=1 must exist"
        assert row[0] == 1
        assert row[1] == "บริษัท ฮาร์ทวอมมิ่ง จำกัด", f"Expected 'บริษัท ฮาร์ทวอมมิ่ง จำกัด', got '{row[1]}'"
