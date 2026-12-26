from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
from openpyxl import load_workbook

with sync_playwright() as pw, TemporaryDirectory() as tmp:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 375, "height": 810})
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    page.click("#demo")
    assert "10,200" in page.inner_text("#net")
    page.check("#dedup")
    assert "10,850" in page.inner_text("#net")
    assert "1,180" in page.inner_text("#gst")
    page.fill("#rate", "0")
    assert "8,333.33" in page.inner_text("#emi")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    with page.expect_download() as download:
        page.click("#save")
    path = Path(tmp) / "report.xlsx"
    download.value.save_as(path)
    book = load_workbook(path)
    assert book["Summary"]["B8"].value == 10850
    assert book["Data"]["B3"].value == "Rent"
    assert book["Data"].max_row == 5
    page.evaluate('s=>load(s)', 'Name,Amount\n"Smith, A","1,500"\nTest,invalid')
    assert "1,500" in page.inner_text("#income")
    assert "1 invalid" in page.inner_text("#status")
    page.evaluate('s=>load(s)', 'Name,Amount\nbroken')
    assert page.is_disabled("#save")
    browser.close()
    print("Passed")
