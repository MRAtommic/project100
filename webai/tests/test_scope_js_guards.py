# -*- coding: utf-8 -*-
"""
test_scope_js_guards.py — Verification test ensuring removed DOM elements (e.g. social feed)
do not have unguarded property access in chat.js, preventing client-side script termination.
"""

import os
from pathlib import Path

def test_feed_elements_null_guards():
    js_path = Path(__file__).parent.parent / "static" / "js" / "chat.js"
    assert js_path.exists(), "chat.js must exist"
    
    content = js_path.read_text(encoding="utf-8")
    
    # 1. submitPostBtn must be guarded
    assert "if (typeof submitPostBtn !== 'undefined' && submitPostBtn)" in content or "if (submitPostBtn)" in content
    # 2. postFileInput must be guarded
    assert "if (typeof postFileInput !== 'undefined' && postFileInput)" in content or "if (postFileInput)" in content
    # 3. closeEditPostModal must be guarded
    assert "if (typeof closeEditPostModal !== 'undefined' && closeEditPostModal)" in content or "if (closeEditPostModal)" in content
    # 4. saveEditPostBtn must be guarded
    assert "if (typeof saveEditPostBtn !== 'undefined' && saveEditPostBtn)" in content or "if (saveEditPostBtn)" in content
