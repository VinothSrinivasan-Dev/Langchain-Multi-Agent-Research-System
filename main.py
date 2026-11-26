from src.tools.tools import web_search, scrape_url
from src.pipelines.pipeline import run_research_pipeline
# output = web_search.invoke("What is the latest research about AI for Medical Coding")

topic = "The impact of AI on the job market in 2026"

run_research_pipeline(topic)
