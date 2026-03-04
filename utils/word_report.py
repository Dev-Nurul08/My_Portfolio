from docx import Document
import pandas as pd


def generate_word_report(csv_file):

    df = pd.read_csv(csv_file)

    document = Document()

    document.add_heading("AI Lead Report", 0)

    table = document.add_table(rows=1, cols=6)

    headers = table.rows[0].cells
    headers[0].text = "Business"
    headers[1].text = "Address"
    headers[2].text = "Website"
    headers[3].text = "Industry"
    headers[4].text = "Website Score"
    headers[5].text = "Opportunity Score"

    for _, row in df.iterrows():

        cells = table.add_row().cells

        cells[0].text = str(row["business_name"])
        cells[1].text = str(row["address"])
        cells[2].text = str(row["website"])
        cells[3].text = str(row["industry"])
        cells[4].text = str(row["website_score"])
        cells[5].text = str(row["opportunity_score"])

    document.save("output/leads_report.docx")

    print("Word report saved")