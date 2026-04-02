# SQL Parser Project (SQL to NoSQL Transpiler)

This repository contains a SQL-to-MongoDB transpiler with an interactive web UI. It supports SQL parsing, AST/UAST generation, and target query formatting.

## 📦 Project Structure

- `ast_to_uast.py` - AST to UAST converter
- `main.py` - CLI runner for parser and transformer
- `sql_parser/` - parser and AST builder (ANTLR4 generated files)
- `transformer/` - SQL to MongoDB translator
- `web/` - Flask + frontend (HTML/CSS/JS)

## 🛠️ Prerequisites

- Python 3.8+
- pip
- Node.js (optional; only for development / static tooling)

## 🚀 Setup (Linux / macOS)

```bash
cd /home/aakansha/sql-parser-project
python3 -m venv .venv
source .venv/bin/activate
pip install -r web/requirements.txt

cd web
python server.py
```

Open a browser at `http://localhost:5000`.

## 🚀 Setup (Windows)

```powershell
cd C:\path\to\sql-parser-project
python -m venv .venv
.\.venv\Scripts\activate
pip install -r web\requirements.txt

cd web
python server.py
```

Open in browser: `http://localhost:5000`.

## 🧪 Run with CLI (optional)

From project root:

```bash
python main.py "SELECT name, age FROM users WHERE age > 25 LIMIT 10"
```

This runs parser+transformer and prints output.

## 🌐 Web UI Usage

1. Enter SQL in textarea
2. Click **Convert to MongoDB** or press `Ctrl+Enter`
3. Use tabs for `AST`, `UAST`, `MongoDB Query`
4. Copy output with **Copy** buttons

## 🧩 Common commands

- Clear fields: `Clear`
- Load sample query: `Examples`
- Reset results: `Clear` in results panel

## 🐛 Troubleshooting

- Ensure Flask dependencies installed:
  - `pip install Flask Flask-CORS`
- If port 5000 is in use, stop conflicting process or use another port in `server.py`.
- If query conversion fails, check SQL syntax and supported features.

## ♻️ Keep it updated

- Run `pip install -r web/requirements.txt` after clones
- Refresh browser or clear cache when CSS/JS changes

## 📁 Notes

- There is a secondary UI-specific README at `web/README.md`.
- If using GitHub, add a `.gitignore` for `.venv`, `__pycache__`, etc.

---

Enjoy converting SQL to MongoDB queries!
