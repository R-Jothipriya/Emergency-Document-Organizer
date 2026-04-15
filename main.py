from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
from db import conn, cursor
from email_utils import send_email

app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ---------------- Home Page ----------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# ---------------- Registration ----------------
@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.post("/register")
def register_user(username: str = Form(...), email: str = Form(...), password: str = Form(...)):
    try:
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password)
        )
        conn.commit()
        return RedirectResponse("/login", status_code=303)
    except Exception as e:
        return HTMLResponse(f"<h3>Error: {str(e)}. Go back and try again.</h3>")

# ---------------- Login ----------------
@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login_user(username: str = Form(...), password: str = Form(...)):
    cursor.execute("SELECT id FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    if user:
        user_id = user[0]
        return RedirectResponse(f"/dashboard/{user_id}", status_code=303)
    return HTMLResponse("<h3>Invalid credentials. Go back and try again.</h3>")

# ---------------- Dashboard ----------------
@app.get("/dashboard/{user_id}", response_class=HTMLResponse)
def dashboard(request: Request, user_id: int):
    cursor.execute("SELECT * FROM documents WHERE user_id=?", (user_id,))
    documents = cursor.fetchall()

    # Calculate status
    safe, expiring_soon, expired = 0, 0, 0
    today = datetime.now().date()
    updated_documents = []

    for doc in documents:
        doc_id, u_id, name, number, expiry_str, reminder_before = doc
        try:
            expiry_date = datetime.strptime(expiry_str, "%Y-%m-%d").date()
            delta = (expiry_date - today).days
            if delta > 30:
                status = "Safe"
                safe += 1
            elif 0 < delta <= 30:
                status = "Expiring Soon"
                expiring_soon += 1
            else:
                status = "Expired"
                expired += 1
        except:
            status = "Expired"
            expired += 1

        updated_documents.append({
            "id": doc_id,
            "name": name,
            "number": number,
            "expiry_date": expiry_str,
            "reminder_before": reminder_before,
            "status": status
        })

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "user_id": user_id,
        "total": len(documents),
        "safe": safe,
        "expiring_soon": expiring_soon,
        "expired": expired,
        "documents": updated_documents
    })

# ---------------- Add Document ----------------
@app.post("/add_document/{user_id}")
def add_document(
    user_id: int,
    name: str = Form(...),
    number: str = Form(None),
    expiry_date: str = Form(...),
    reminder_before: str = Form(...)
):
    cursor.execute(
        "INSERT INTO documents (user_id, name, number, expiry_date, reminder_before) VALUES (?, ?, ?, ?, ?)",
        (user_id, name, number, expiry_date, reminder_before)
    )
    conn.commit()

    # Optional: send email notification
    cursor.execute("SELECT email FROM users WHERE id=?", (user_id,))
    user_email = cursor.fetchone()[0]
    try:
        send_email(
            user_email,
            f"Document Added: {name}",
            f"Your document '{name}' has been added and expires on {expiry_date}. Reminder: {reminder_before}"
        )
    except:
        pass  # Fail silently if email not configured

    return RedirectResponse(f"/dashboard/{user_id}", status_code=303)

# ---------------- Delete Document ----------------
@app.post("/delete_document/{doc_id}/{user_id}")
def delete_document(doc_id: int, user_id: int):
    cursor.execute("DELETE FROM documents WHERE id=?", (doc_id,))
    conn.commit()
    return RedirectResponse(f"/dashboard/{user_id}", status_code=303)

# ---------------- Update Document (POST) ----------------
@app.post("/update_document/{doc_id}/{user_id}")
def update_document(
    doc_id: int,
    user_id: int,
    name: str = Form(...),
    number: str = Form(None),
    expiry_date: str = Form(...),
    reminder_before: str = Form(...)
):
    cursor.execute(
        "UPDATE documents SET name=?, number=?, expiry_date=?, reminder_before=? WHERE id=?",
        (name, number, expiry_date, reminder_before, doc_id)
    )
    conn.commit()
    return RedirectResponse(f"/dashboard/{user_id}", status_code=303)

# ---------------- Edit Document Page (GET) ----------------
@app.get("/edit_document/{doc_id}/{user_id}", response_class=HTMLResponse)
def edit_document_page(request: Request, doc_id: int, user_id: int):
    cursor.execute("SELECT * FROM documents WHERE id=? AND user_id=?", (doc_id, user_id))
    doc = cursor.fetchone()
    if not doc:
        return HTMLResponse("<h3>Document not found</h3>")

    doc_id, u_id, name, number, expiry_str, reminder_before = doc
    return templates.TemplateResponse("edit_document.html", {
        "request": request,
        "user_id": user_id,
        "doc": {
            "id": doc_id,
            "name": name,
            "number": number,
            "expiry_date": expiry_str,
            "reminder_before": reminder_before
        }
    })

# ---------------- Delete Document Page (GET) ----------------
@app.get("/delete_document_page/{doc_id}/{user_id}", response_class=HTMLResponse)
def delete_document_page(request: Request, doc_id: int, user_id: int):
    cursor.execute("SELECT * FROM documents WHERE id=? AND user_id=?", (doc_id, user_id))
    doc = cursor.fetchone()
    if not doc:
        return HTMLResponse("<h3>Document not found</h3>")

    doc_id, u_id, name, number, expiry_str, reminder_before = doc
    return templates.TemplateResponse("delete_document.html", {
        "request": request,
        "user_id": user_id,
        "doc": {
            "id": doc_id,
            "name": name
        }
    })

# ---------------- Documents List ----------------
@app.get("/documents/{user_id}", response_class=HTMLResponse)
def documents_list(request: Request, user_id: int):
    cursor.execute("SELECT * FROM documents WHERE user_id=?", (user_id,))
    documents = cursor.fetchall()
    updated_documents = []

    today = datetime.now().date()
    for doc in documents:
        doc_id, u_id, name, number, expiry_str, reminder_before = doc
        try:
            expiry_date = datetime.strptime(expiry_str, "%Y-%m-%d").date()
            delta = (expiry_date - today).days
            if delta > 30:
                status = "Safe"
            elif 0 < delta <= 30:
                status = "Expiring Soon"
            else:
                status = "Expired"
        except:
            status = "Expired"

        updated_documents.append({
            "id": doc_id,
            "name": name,
            "number": number,
            "expiry_date": expiry_str,
            "reminder_before": reminder_before,
            "status": status
        })

    return templates.TemplateResponse("documents.html", {
        "request": request,
        "user_id": user_id,
        "documents": updated_documents
    })