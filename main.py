import pandas as pd

from scraper.google_maps_scraper import scrape_google_maps
from analyzer.google_website_finder import find_business_websites
from analyzer.website_analyzer import analyze_leads
from utils.word_report import generate_word_report


def run_pipeline():

    print("Starting Lead Scraper...")

    queries = [
        "schools in navsari"
       
    ]

    all_leads = []

    for query in queries:

        print("Scraping:", query)

        leads = scrape_google_maps(query)

        if leads:
            all_leads.extend(leads)

    if len(all_leads) == 0:
        print("No leads found")
        return

    df = pd.DataFrame(all_leads)

    df.to_csv("output/leads.csv", index=False)

    print("Initial leads saved")

    find_business_websites("output/leads.csv")

    df = pd.read_csv("output/leads_with_websites.csv")

    df = analyze_leads(df)

    df.to_csv("output/final_leads.csv", index=False)

    print("Final leads saved")

    generate_word_report("output/final_leads.csv")

    print("Word report generated successfully")


if __name__ == "__main__":
    run_pipeline()