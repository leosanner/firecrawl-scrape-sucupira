import json
import os

# Read -> Structure data -> record || r -> w

{
    "idx": {}
}

def read_json(path_file:str):

    if not path_file.endswith(".json"):
        raise RuntimeError("Invalid format, only allows [.json]")

    if not os.path.exists(path_file):
        print("exists")

        if len(path_file.split("/")) > 0:
            os.makedirs(path_file.split("/")[0],
                        exist_ok=True)

        with open(path_file, "x") as file:
            pass
        
        print("File do not exist. Created one ...")
        return
    
    with open(path_file, "r", encoding="utf-8") as file:
        content = json.load(file)
        if content: return content;

    return None


def write_new_file_json(path_file:str, objects:list):

    if not path_file.endswith(".json"):
        raise RuntimeError("Invalid format, only allows [.json]")

    with open(path_file, "w", encoding="utf-8") as file:
        json.dump(objects, file, indent=2, ensure_ascii=False)

    return


def write_idx_json(objects:list, path_file:str, new_file:str):
    """
    Function that store data in json format:
    {
        "idx": obj
    }
    """

    content = {}
    current_file_content = read_json(path_file)

    if current_file_content:
       content = dict(current_file_content)

    current_idx = len(content)
    
    for obj in objects:
        content[current_idx] = obj
        current_idx += 1 

    write_new_file_json(new_file, content)