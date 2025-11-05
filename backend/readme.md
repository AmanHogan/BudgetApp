# Backend


##  Requirements
- **Python 3.10+**
- **pip**
- **virtualenv**

---

## 1. Clone or Create Project Folder
```bash
cd backend
```

---

## 2. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

Install everything:
```bash
pip install -r requirements.txt
```

Run the server:
```bash
uvicorn main:app --reload
```

Server will start at:
 [http://127.0.0.1:8000](http://127.0.0.1:8000)

Swagger UI (API docs):
 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## Deactivate Virtual Environment
```bash
deactivate
```
