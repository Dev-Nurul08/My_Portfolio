import random


def analyze_leads(df):

    website_scores = []
    opportunity_scores = []

    for _, row in df.iterrows():

        website = row.get("website", "No Website")

        if website == "No Website":
            website_score = 0
            opportunity_score = 10

        else:
            website_score = random.randint(40, 90)
            opportunity_score = max(1, 10 - website_score // 10)

        website_scores.append(website_score)
        opportunity_scores.append(opportunity_score)

    df["website_score"] = website_scores
    df["opportunity_score"] = opportunity_scores

    return df