from tabulate import tabulate

def display_leads(leads):

    if not leads:
        print("No leads found.")
        return

    headers = leads[0].keys()

    rows = [lead.values() for lead in leads]

    table = tabulate(rows, headers=headers, tablefmt="grid")

    print(table)