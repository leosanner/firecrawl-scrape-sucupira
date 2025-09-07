from firecrawl import Firecrawl
import os
import dotenv
import json
from pydantic import BaseModel, Field
from typing import List
from utils import write_idx_json

dotenv.load_dotenv()
API_KEY = os.getenv("API_KEY")

ARTICLES_INFORMATION_PATH = "scrape/metadata_articles.json"
FILE_NAME = "articles_objects.jsonl"

content = {}

class StructuredResponse(BaseModel):
    article_name: str = Field(..., description = "Article name of the current page.")
    author: str = Field(..., description = "Owner / Publisher of the article.")
    examination_board: List[str] = Field(..., description = "Names that exam the current article.")
    pos_grad_program: str = Field(..., description = "Name of the program related to the author graduation")
    institution: str = Field(..., description = "Institution")
    defense_date: str = Field(..., description = "Defense date")
    research_line: str = Field(..., description = "Research line")


with open("scrape_link_results-example.json", "r", encoding="UTF-8") as file:
    content = json.load(file)

if content:
    url_links = content['json']['urlLinks']

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "a", encoding="utf-8") as file:
           for obj in url_links:
               file.write(json.dumps(obj, ensure_ascii=False) + "\n")
                 
try:
    app = Firecrawl(api_key=API_KEY)

except Exception as e:
    print(f"Problem innitializing Firecrawl: {e}")

if app:
    scrape_results = ARTICLES_INFORMATION_PATH

    with open("scrape_link_results-example.json", "r", encoding="utf-8") as file:
        content = json.load(file)
        obj_links = content['json']['urlLinks']

        error_count = 0
        count = 1

        for obj in obj_links:

            try: 
                result = app.scrape(
                    obj["url"],
                    formats=[{
                        "type": "json",
                        "schema": StructuredResponse,
                        "prompt" : (
                            "You must search for the current article information, always persist to find:['article_name'] ['examination_board']"
                        )
                    }]
                )

                result_dump = result.model_dump()

                if result_dump:
                    write_idx_json(
                        [result_dump["json"]],
                        scrape_results,
                        scrape_results
                    )

            except Exception as e:
                error_count += 1
                print(f"Erro in doc {count}")
                print(f"Problem to scrape: {e}")

            print(f"Scrape of object: {count}/{len(obj_links)} concluded.")
            count += 1

            if error_count >= 2:
                print("Reache the limit of errors")
                break
