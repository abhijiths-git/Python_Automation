# Core Automation Suite: API, Database, and UI Validation

A robust, Python-based test automation framework designed to validate data integrity across multiple application layers. This suite uses `pytest` as the core execution engine to assert logical constraints, verify network communications, and cross-reference database states.

## 🛠️ Technology Stack
* **Language:** Python 3
* **Test Runner:** `pytest`
* **API Testing:** `requests` (RESTful CRUD operations)
* **Database:** `sqlite3` (In-memory pipeline validation)
* **UI Automation:** `playwright` (Lightweight browser verification)

## 🏗️ Architecture & Coverage

* **`test_automation.py` (Logical Data Layer):** 
  Validates strict data constraints, exception handling, and Set theory comparisons to isolate mismatched data structures.
* **`test_api.py` (Network Layer):** 
  Executes comprehensive HTTP methods (GET, POST, PUT, DELETE) against live endpoints, parsing JSON payloads and validating HTTP status codes (200, 201, 204).
* **`test_database.py` (Storage Layer):** 
  Establishes in-memory SQLite connections, executes DDL/DML queries, and validates row-level data insertion and extraction.
* **`test_pipeline.py` (Integration Layer):** 
  Performs end-to-end pipeline verification by mapping live web server JSON responses directly against internal database records.
* **`test_ui.py` (Interface Layer):** 
  Utilizes Playwright to perform headless browser interactions, locating DOM elements and asserting UI state changes.

## 🚀 Execution
To run the full multi-layered test suite:
`pytest`