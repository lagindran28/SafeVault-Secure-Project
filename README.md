# SafeVault Secure Application

## Overview
Secure rebuild of SafeVault with Copilot-assisted input validation, SQL injection prevention, RBAC authentication, and XSS remediation.

## Copilot Usage Log
- Prompt 1: "Generate parameterized query for user login preventing SQL injection in Python sqlite3"
- Prompt 2: "Implement RBAC decorator @require_role('admin') with Flask-Login"
- Prompt 3: "Validate email and password input against OWASP cheat sheet, return sanitized errors"
- Prompt 4: "Debug XSS vulnerability in search results page, escape user input"
- Prompt 5: "Generate pytest security tests for SQL injection, XSS, and unauthorized access"

## Vulnerabilities Fixed
See SECURITY_SUMMARY.md

## How to Run Tests
pytest -v tests/