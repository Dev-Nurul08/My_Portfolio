import pandas as pd

def save_leads(leads):

    df = pd.DataFrame(leads)

    df.to_csv("output/leads.csv", index=False)

    print("Leads saved successfully.")