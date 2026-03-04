import pandas as pd
from googlesearch import search
import time


def find_business_websites(input_csv="output/leads.csv"):

    df = pd.read_csv(input_csv)

    websites = []

    for index, row in df.iterrows():

        business = row["business_name"]
        address = row["address"]

        query = f"{business} {address} official website"

        print("Searching:", query)

        website = "No Website"

        try:

            results = search(query, num_results=5)

            for url in results:

                if not any(x in url for x in [
                    "facebook",
                    "instagram",
                    "linkedin",
                    "justdial",
                    "indiamart",
                    "youtube"
                ]):
                    website = url
                    break

        except:
            website = "Search Error"

        websites.append(website)

        time.sleep(2)

    df["website"] = websites

    df.to_csv("output/leads_with_websites.csv", index=False)

    print("Website detection completed")