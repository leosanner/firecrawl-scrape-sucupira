from firecrawl import Firecrawl
from pydantic import BaseModel, Field
from typing import List
import os
import dotenv
import json
from pprint import pprint

dotenv.load_dotenv()
API_KEY = os.getenv("API_KEY")

WEBSITE_URL = "https://sucupira.capes.gov.br/observatorio/teses-e-dissertacoes?search=petr%C3%B3leo&size=100&page=2"
FILE_STORE_PATH = "articles-links/scrape_link_results-200p.json"

os.makedirs(os.path.dirname(FILE_STORE_PATH), exist_ok=True)

firecrawl = Firecrawl(api_key=API_KEY)

class LinkInformation(BaseModel):
    name: str = Field(..., description="Article link")
    description: str = Field(..., description="Information related to the link")
    url: str = Field(..., description="Url for the page article")

class OutputSchema(BaseModel):
    urlLinks:List[LinkInformation]

try:
    result = firecrawl.scrape(
        WEBSITE_URL,
        formats=[{
            "type":"json",
            "schema":OutputSchema,
            "prompt": (
                "You have a list of articles in this page, you must store each article name, url for the page article and description."
            )
        }],
        proxy="auto",
        only_main_content=False,
        timeout=60000,
        wait_for=3000
    )

except Exception as e:
    print(f"Error due firecrawl scrapping: {e}")

if result:
    pprint(result.model_dump())

    try:
        with open("articles-links/safe_file.txt", "w", encoding="UTF-8") as file:
            file.write(str(result))

    except Exception as e:
        print(f"Error with writing txt file: {e}")

    try:
        with open(FILE_STORE_PATH, "w", encoding="UTF-8") as file:
            json.dump(result.model_dump(), file, indent=2, ensure_ascii=False)

    except Exception as e:
        print(f"Error with json dump: {e}")