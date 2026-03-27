import gspread
from oauth2client.service_account import ServiceAccountCredentials

def save_to_sheets(actions, summary, sheet_id):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json", scope
    )

    client = gspread.authorize(creds)
    sheet = client.open_by_key(sheet_id).sheet1

    for action in actions:
        sheet.append_row([
            action["task"],
            action["person"],
            action["deadline"],
            summary
        ])