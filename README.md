# SmartExcel Toolkit

An offline CSV cleaner and cash flow dashboard for students, freelancers and small businesses. Runs in your browser without a server or installation.

## Quick start

Download index.html and open it in Chrome or Edge. Select **Try sample**, then **Remove identical rows**. The sample has two identical printing entries. Removing one leaves ₹15,500 income, ₹4,650 expenses and ₹10,850 net. Click **Download Excel report** for Data and Summary sheets.

## Your data

Export one sheet as comma-separated UTF-8 CSV with headers. Choose the signed amount column. Use plain numbers like 1200.50 or -350. Keep all amounts in INR. Other columns are exported as text. The app trims outer spaces and skips blank rows. Invalid amounts remain in the data but are excluded from totals. Review the count before using a report. Identical transactions can be legitimate, so deduplication is optional.

Limit files to 2 MB, 50,000 data rows and 100 columns. Input is CSV only. Existing Excel formats and formulas are not preserved. GST and EMI estimates are separate from the export. Enter your own applicable rate. No analytics or external requests.

## Contributing

Report problems with fictional data, browser version, expected result and actual result. Avoid sharing personal financial records. For optional browser tests run:

    python -m pip install playwright openpyxl
    python -m playwright install chromium
    python test.py

MIT licensed. See LICENSE.
