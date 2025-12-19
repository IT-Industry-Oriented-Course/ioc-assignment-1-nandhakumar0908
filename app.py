from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import json

from agent.safety import safety_check
from agent.agent import run_agent

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


def render_page(result=None):
    with open("templates/index.html", "r", encoding="utf-8") as f:
        html = f.read()

    if result:
        import json
        pretty = json.dumps(result, indent=4)

        html = html.replace(
            "<!-- RESULT_PLACEHOLDER -->",
            f"<pre class='json-box'>{pretty}</pre>"
        )
    else:
        html = html.replace("<!-- RESULT_PLACEHOLDER -->", "")

    return html



@app.get("/", response_class=HTMLResponse)
def home():
    return render_page()


@app.post("/run", response_class=HTMLResponse)
def run_workflow(
    request_text: str = Form(...),
    dry_run: bool = Form(False)
):
    safe, msg = safety_check(request_text)
    if not safe:
        return render_page({"status": "rejected", "reason": msg})

    result = run_agent(request_text, dry_run=dry_run)
    return render_page(result)
