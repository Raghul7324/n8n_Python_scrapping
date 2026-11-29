import requests 
from bs4 import BeautifulSoup

from config import Headers, URL, TIMEOUT, TOP_N


def fetch_top_headlines(url:str,headers:dict,limit: int =5,timeout: int=10)->list[str]:
    response = requests.get(url,headers=headers,timeout=timeout)
    response.raise_for_status()
    soup= BeautifulSoup(response.text,"html.parser")
    headlines : list[str] = []
    seen: set[str] = set()

    for heading in soup.find_all("h2"):
       text = " ".join(heading.get_text().split())
       if len(text)<15:
           continue
       if text not in seen:
           seen.add(text)
           headlines.append(text)
       if len(headlines)==limit:
           break

    return headlines

def main() -> None:
    try:
        headlines = fetch_top_headlines(URL,Headers,limit = TOP_N, timeout = TIMEOUT)

        if not headlines:
            print("No headlines found. The page structure may have changed or loaded dynamically.")
            return
       
        print(f"Top {len(headlines)} BBC News Headlines:\n")
        for idx, headline in enumerate(headlines, start=1):
            print(f"{idx}. {headline}")

    except requests.RequestException as exc:
        print(f"Failed to fetch {URL}: {exc}")

if __name__ == "__main__":
    main()