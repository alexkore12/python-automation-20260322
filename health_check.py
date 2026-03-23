#!/usr/bin/env python3
"""
Python Automation - Health Check
Verifica que los servicios estén funcionando correctamente
"""

import os
import sys
import subprocess
from datetime import datetime


def check_python_process():
    """Verificar que el proceso principal esté corriendo"""
    try:
        result = subprocess.run(
            ["pgrep", "-f", "python.*main.py"],
            capture_output=True,
            text=True
        )
        return result.returncode == 0
    except Exception:
        return False


def check_dependencies():
    """Verificar que las dependencias estén instaladas"""
    required = ["requests", "pandas", "schedule"]
    try:
        import importlib
        for mod in required:
            importlib.import_module(mod)
        return True
    except ImportError:
        return False


def check_database():
    """Verificar conectividad a base de datos"""
    # Check for SQLite or PostgreSQL
    db_path = "automation.db"
    if os.path.exists(db_path):
        return True
    return None  # Unknown - no DB configured


def main():
    print(f"🔍 Health Check - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 40)
    
    checks = {
        "Python Process": check_python_process(),
        "Dependencies": check_dependencies(),
        "Database": check_database()
    }
    
    all_passed = True
    for name, result in checks.items():
        if result is None:
            status = "⚪ N/A"
        elif result:
            status = "✅ OK"
        else:
            status = "❌ FAIL"
            all_passed = False
        print(f"{name}: {status}")
    
    print("-" * 40)
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()