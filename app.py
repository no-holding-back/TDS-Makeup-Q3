from fastapi import FastAPI
import wikipedia

app = FastAPI()

@app.get("/")
async def get_wikipedia_url(topic: str):
    try:
        url = wikipedia.page(topic).url
        return {"topic": topic, "url": url}
    except:
        return {"topic": topic, "url": "https://en.wikipedia.org/wiki/Main_Page"}
