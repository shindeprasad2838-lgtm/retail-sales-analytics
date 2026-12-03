#!/usr/bin/env python3
"""
Start MySQL server and setup retail_user for the retail analytics project.
"""

import subprocess
import time
import os
import sys

print("=" * 60)
print("MySQL Server Setup")
print("=" * 60)

# Step 1: Check if MySQL process is already running
print("\n1. Checking MySQL server status...")
try:
    result = subprocess.run(
        [r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe", "-u", "root", "-e", "SELECT 1"],
        capture_output=True, text=True, timeout=5
    )
    if result.returncode == 0:
        print("   MySQL server is already running")
    else:
        print("   MySQL server not responding, starting...")
        # Step 2: Start MySQL server
        print("   Starting MySQL server...")
        mysql_path = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqld.exe"
        proc = subprocess.Popen(
            [mysql_path, "--user=DELL", "--console"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        # Wait for server to start
        time.sleep(3)

        # Verify it's running
        result = subprocess.run(
            [r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe", "-u", "root", "-e", "SELECT 1"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0:
            print("   ✅ MySQL server started successfully")
        else:
            print(f"   ⚠️  MySQL starting... stderr: {result.stderr.read().decode('utf-8', errors='replace')[:200]}")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Step 3: Create retail_user and database
print("\n2. Setting up retail_user and database...")
try:
    # Try connecting as root first
    result = subprocess.run(
        [r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe", "-u", "root", "-e",
         "CREATE USER IF NOT EXISTS 'retail_user'@'localhost' IDENTIFIED BY 'Retail2024!'; "
         "GRANT ALL PRIVILEGES ON *.* TO 'retail_user'@'localhost' WITH GRANT OPTION; "
         "FLUSH PRIVILEGES;"],
        capture_output=True, text=True, timeout=10
    )
    if result.returncode == 0:
        print("   ✅ retail_user created/verified")
    else:
        print(f"   ⚠️  User setup result: {result.stdout}{result.stderr}")
except Exception as e:
    print(f"   ⚠️  User setup error: {e}")

print("\n" + "=" * 60)
print("Setup complete. You can now run setup_mysql.py")
print("=" * 60)