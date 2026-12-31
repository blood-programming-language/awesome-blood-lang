import json,urllib.parse
from pathlib import Path
def validate(path):
    data=json.loads(Path(path).read_text());urls=set()
    for resource in data:
        assert set(resource)=={"name","url","kind"}
        u=urllib.parse.urlparse(resource["url"])
        assert u.scheme=="https" and u.netloc and u.path not in ("","/") and resource["url"] not in urls
        urls.add(resource["url"])
    return len(data)
if __name__=="__main__":print(f"{validate(Path(__file__).with_name('resources.json'))} resources passed schema checks")
