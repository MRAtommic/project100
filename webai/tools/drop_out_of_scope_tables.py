# -*- coding: utf-8 -*-
"""
tools/drop_out_of_scope_tables.py

Utility script to safely drop out-of-scope database tables in accordance with
the thesis scope alignment plan (§5).

SAFETY GUARANTEES:
1. NEVER executed automatically.
2. Requires explicit `--confirm` flag to execute.
3. Automatically creates a timestamped backup copy before modifying the database.
4. Drops ONLY verified out-of-scope tables.
"""

import os
import sys
import shutil
import sqlite3
import argparse
from datetime import datetime

# Verified out-of-scope tables removed in Steps 3-6
OUT_OF_SCOPE_TABLES = [
    # Social Feed & Interactions (Group 4)
    "posts",
    "post_views",
    "comments",
    "likes",
    # Polls (Group 4)
    "polls",
    "poll_options",
    "poll_votes",
    # Chat Rooms & Group/Private Messaging (Group 4)
    "chat_rooms",
    "room_members",
    "room_messages",
    "group_messages",
    "private_messages",
    "private_message_read_status",
    "message_read_receipts",
    # Wiki, Kanban, Meeting Notes (Group 3)
    "wiki_pages",
    "kanban_columns",
    "kanban_cards",
    "meeting_notes",
    # Lunch Randomizer (Group 2)
    "lunch_places",
    # Stripe Billing Events (Group 6)
    "stripe_processed_events",
]


def drop_tables(db_path: str, dry_run: bool = True) -> list[str]:
    """Drops out-of-scope tables from the specified SQLite database."""
    if not os.path.exists(db_path):
        print(f"[-] Database file not found: {db_path}")
        return []

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Find which out-of-scope tables actually exist
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    existing_tables = {row[0] for row in cur.fetchall()}
    to_drop = [t for t in OUT_OF_SCOPE_TABLES if t in existing_tables]

    if not to_drop:
        print("[*] No out-of-scope tables exist in this database. Schema is clean.")
        conn.close()
        return []

    print(f"[*] Found {len(to_drop)} out-of-scope tables to drop:")
    for t in to_drop:
        print(f"    - {t}")

    if dry_run:
        print("\n[!] DRY RUN: No tables were dropped. Pass --confirm to execute.")
        conn.close()
        return to_drop

    # Create backup before dropping
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"{db_path}.backup_{timestamp}"
    conn.close()

    print(f"\n[*] Creating backup at: {backup_path}")
    shutil.copy2(db_path, backup_path)

    # Reconnect and drop tables
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    dropped = []
    for t in to_drop:
        cur.execute(f"DROP TABLE IF EXISTS {t}")
        dropped.append(t)
        print(f"    [+] Dropped: {t}")

    conn.commit()
    print("[*] Running VACUUM...")
    cur.execute("VACUUM")
    conn.close()

    print(f"\n[+] Successfully dropped {len(dropped)} tables.")
    print(f"[+] Backup preserved at: {backup_path}")
    return dropped


def main():
    parser = argparse.ArgumentParser(
        description="Safely drop out-of-scope tables for thesis scope alignment."
    )
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Confirm dropping tables (required for actual execution).",
    )
    parser.add_argument(
        "--db-path",
        default=os.environ.get("DB_PATH", "chat_history.db"),
        help="Path to SQLite database file (defaults to DB_PATH or chat_history.db).",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("OrgChat AI — Scope Alignment DB Table Cleanup Utility")
    print("=" * 60)
    print(f"Target DB: {args.db_path}")

    if not args.confirm:
        drop_tables(args.db_path, dry_run=True)
        sys.exit(1)
    else:
        drop_tables(args.db_path, dry_run=False)


if __name__ == "__main__":
    main()
