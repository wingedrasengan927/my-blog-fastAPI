from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import yaml

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")
YAML_FILE = "articles.yaml"

def load_articles():
    """Reads and parses the articles.yaml metadata file."""
    with open(YAML_FILE, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    articles = data.get("articles", [])
    
	# parse tags
    for article in articles:
        tags = article.get("tags")
        article["tags"] = [t.strip() for t in tags.split(",") if t.strip()]
            
    return articles

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Renders the homepage listing all articles."""
    articles = load_articles()
    return templates.TemplateResponse(request=request, name="index.html", context={"articles": articles})

@app.get("/blog/{slug}", response_class=HTMLResponse)
async def view_article(request: Request, slug: str):
    """Fetches an article by slug and renders its referenced HTML file."""
    articles = load_articles()
    
    article = next((a for a in articles if a.get("slug") == slug), None)
    if not article:
        return HTMLResponse(content="Article not found", status_code=404)
        
    html_path = article.get("reference")
    with open(html_path, "r", encoding="utf-8") as f:
        content_html = f.read()

    return templates.TemplateResponse(request=request, name="article.html", context={
        "article": article,
        "content_html": content_html
    })