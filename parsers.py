from bs4 import BeautifulSoup
from utils import normalize

def parse_regions(html):
    soup = BeautifulSoup(html, "lxml")
    return [{"region_name": normalize(x.select_one("h2.region-name").get_text()), "listing_file": x.get("data-file","")} for x in soup.select("div.region-card")]

def parse_company_listing(html, region_name):
    soup = BeautifulSoup(html, "lxml")
    items = []
    for row in soup.select("div.company-row"):
        items.append({
            "region": region_name,
            "company_name": normalize(row.select_one("h3.company-name").get_text()),
            "industry": normalize(row.select_one("span.industry").get_text()),
            "detail_file": row.get("data-detail-file",""),
        })
    return items

def parse_company_detail(html):
    soup = BeautifulSoup(html, "lxml")
    def pick(sel):
        node = soup.select_one(sel)
        return normalize(node.get_text()) if node else ""
    return {
        "city": pick("span.city"),
        "website": pick("a.website"),
        "email": pick("a.email"),
        "phone": pick("span.phone"),
        "description": pick("div.description"),
    }
