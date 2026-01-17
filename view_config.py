#!/usr/bin/env python3
"""View current feeds and topics configuration"""

import sqlite3

conn = sqlite3.connect('news.db')
cursor = conn.cursor()

print("=== FEEDS ===")
cursor.execute("SELECT id, name, url, active FROM feeds")
for row in cursor.fetchall():
    status = "[ACTIVE]" if row[3] else "[INACTIVE]"
    print(f"{status} [{row[0]}] {row[1]}: {row[2]}")

print("\n=== CATEGORIES ===")
cursor.execute("SELECT id, name, active FROM categories")
for row in cursor.fetchall():
    status = "[ACTIVE]" if row[2] else "[INACTIVE]"
    print(f"{status} [{row[0]}] {row[1]}")

print("\n=== TOPICS ===")
cursor.execute("SELECT t.id, t.name, t.keywords, t.active, c.name FROM topics t LEFT JOIN categories c ON t.category_id = c.id")
for row in cursor.fetchall():
    status = "[ACTIVE]" if row[3] else "[INACTIVE]"
    category = row[4] if row[4] else "No category"
    print(f"{status} [{row[0]}] {row[1]} ({category})")
    print(f"    Keywords: {row[2]}")

conn.close()
