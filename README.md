# Flask HTTP Server & API Engine

A lightweight, multi-format Python/Flask web server built to demonstrate foundational HTTP concepts, content-type negotiation, dynamic template rendering, and routing.

---

## 📌 Project Overview

When a client (such as a web browser or API consumer) communicates with a web server, it sends an HTTP request expecting a specific HTTP response format and status code. 

This project implements a custom HTTP web server using **Flask** that showcases how to serve various data types and content formats over HTTP:
- **Inline HTML strings**
- **HTML templates loaded from disk**
- **Structured JSON responses**
- **CSV exports as file attachments**
- **Raw XML documents**

---

## 🚀 Features

- **Dynamic Content Negotation:** Responds with proper `Content-Type` headers (`text/html`, `application/json`, `text/csv`, `application/xml`).
- **Disk Template Rendering:** Uses Flask's `render_template` engine to serve custom HTML files.
- **File Download Trigger:** Utilizes `Content-Disposition` headers to trigger direct file downloads (`users.csv`).
- **Route Handling:** Maps specific URI endpoints to dedicated handler functions.
- **Error Handling:** Features custom 404 handler for non-existent routes.

---

## 📂 Project Structure

```text
Flask-http-server-project/
├── templates/
│   └── index.html      # HTML template served at /html-file
├── .gitignore          # Excludes venv, cache files, etc.
├── app.py              # Main Flask server implementation
└── README.md           # Project documentation

