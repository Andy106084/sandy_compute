from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import webbrowser
from threading import Timer

from utils import calculate_steps

app = FastAPI()

# CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
# Ensure the directory exists
static_dir = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open(os.path.join(static_dir, "index.html"), "r", encoding="utf-8") as f:
        return f.read()

@app.post("/api/calculate")
async def calculate(
    total_cumulative: int = Form(...),
    finance_deduction: int = Form(...),
    amortization: int = Form(...),
    mgmt_fee_percent: float = Form(...),
    tax_percent: float = Form(...)
):
    # No file extraction needed
    
    steps = calculate_steps(total_cumulative, finance_deduction, mgmt_fee_percent, amortization, tax_percent)
    
    return {
        "steps": steps
    }

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    # Timer to open browser after server starts
    Timer(1.5, open_browser).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)
