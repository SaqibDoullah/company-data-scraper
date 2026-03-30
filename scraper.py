from pathlib import Path
from config import BASE_DIR
from parsers import parse_regions, parse_company_listing, parse_company_detail
from utils import validate, dedupe, export_csv, export_json

REQUIRED = ("region", "company_name", "industry", "website", "city")

def main():
    base = Path(BASE_DIR)
    regions = parse_regions((base/"regions.html").read_text(encoding="utf-8"))
    records = []
    for region in regions:
        listings = parse_company_listing((base/region["listing_file"]).read_text(encoding="utf-8"), region["region_name"])
        for company in listings:
            detail = parse_company_detail((base/company["detail_file"]).read_text(encoding="utf-8"))
            record = {
                "region": company["region"],
                "company_name": company["company_name"],
                "industry": company["industry"],
                "city": detail["city"],
                "website": detail["website"],
                "email": detail["email"],
                "phone": detail["phone"],
                "description": detail["description"],
            }
            if validate(record, REQUIRED):
                records.append(record)
    records = dedupe(records, ("company_name", "website"))
    print(f"Saved {len(records)} records")
    print(export_csv(records))
    print(export_json(records))

if __name__ == "__main__":
    main()
