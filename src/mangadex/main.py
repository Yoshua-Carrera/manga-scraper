import requests
from pprint import pprint
from requests.models import Response
from ..shared.models.mangadex_models import MangaAPIResponse

base_url = "https://api.mangadex.org"
title = "Kanojyo to Himitsu to Koimoyou"
limit = "5"


def main():
    r: Response = requests.get(
        f"{base_url}/manga", params={"title": title, "limit": limit}
    )
    data: MangaAPIResponse = r.json()
    pprint(data)


if __name__ == "__main__":
    main()
