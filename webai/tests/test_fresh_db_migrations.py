import unittest
import sqlite3
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from db.schema import init_db
from db.migrations import run_migrations, MIGRATIONS
from tools.drop_out_of_scope_tables import drop_tables, OUT_OF_SCOPE_TABLES
import tempfile
import shutil


class TestFreshDBMigrations(unittest.TestCase):
    def test_fresh_database_runs_all_migrations_without_error(self):
        """U0-4: Verify a fresh SQLite database completes all migrations cleanly."""
        conn = sqlite3.connect(":memory:")
        try:
            # 1. Initialize schema (which internally calls run_migrations)
            init_db(conn)

            # 2. Check _migrations table to ensure all migrations were applied
            cur = conn.cursor()
            cur.execute("SELECT version FROM _migrations")
            applied_in_db = [row[0] for row in cur.fetchall()]
            expected_versions = [m[0] for m in MIGRATIONS]
            self.assertEqual(len(applied_in_db), len(expected_versions))

            # 3. Running run_migrations again should be idempotent (return 0 new)
            applied_again = run_migrations(conn)
            self.assertEqual(len(applied_again), 0)

            # 4. Verify leave_requests table has org_id column and index works
            cur.execute("PRAGMA table_info(leave_requests)")
            cols = [row[1] for row in cur.fetchall()]
            self.assertIn("org_id", cols, "leave_requests must have org_id column")

            # 5. Verify index exists
            cur.execute("PRAGMA index_list(leave_requests)")
            indexes = [row[1] for row in cur.fetchall()]
            self.assertIn("idx_leave_org_user", indexes)
            self.assertIn("idx_leave_org_status", indexes)
        finally:
            conn.close()

    def test_drop_out_of_scope_tables_utility(self):
        """Verify drop_out_of_scope_tables safely backs up and drops only out-of-scope tables."""
        temp_dir = tempfile.mkdtemp(prefix="test_drop_tables_")
        test_db = os.path.join(temp_dir, "test.db")
        try:
            conn = sqlite3.connect(test_db)
            init_db(conn)
            conn.close()

            # 1. Dry run should not drop anything
            dropped_dry = drop_tables(test_db, dry_run=True)
            self.assertTrue(len(dropped_dry) > 0)

            # Verify tables still exist
            conn = sqlite3.connect(test_db)
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables_after_dry = {r[0] for r in cur.fetchall()}
            conn.close()
            self.assertIn(dropped_dry[0], tables_after_dry)

            # 2. Confirmed drop
            dropped_real = drop_tables(test_db, dry_run=False)
            self.assertEqual(dropped_dry, dropped_real)

            # Verify dropped tables are gone, but in-scope tables remain
            conn = sqlite3.connect(test_db)
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables_after_drop = {r[0] for r in cur.fetchall()}
            conn.close()

            for t in OUT_OF_SCOPE_TABLES:
                self.assertNotIn(t, tables_after_drop)

            # In-scope thesis tables MUST remain
            in_scope_core = [
                "user_profiles", "user_settings", "file_integrity_records",
                "drive_logs", "audit_logs", "leave_requests", "user_leave_quotas",
                "quotations", "time_attendance", "kb_categories", "messages"
            ]
            for t in in_scope_core:
                self.assertIn(t, tables_after_drop, f"In-scope table {t} must NOT be dropped")

            # Verify backup file was created
            backups = [f for f in os.listdir(temp_dir) if "backup" in f]
            self.assertTrue(len(backups) >= 1, "Backup file must be created before dropping")
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == '__main__':
    unittest.main()
