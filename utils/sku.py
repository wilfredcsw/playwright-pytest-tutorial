import re
from playwright.sync_api import Page, expect

def get_customer_barcode_value_from_sku_master(
    page: Page,
    company_name: str,
    sku_code: str,
    # Add more barcode types to this list if needed, e.g. "EAN", "UPC"
    allowed_barcode_types: list[str] = ["Customer", "EAN"]
):
    page.goto("http://52.74.129.113/sku/sku-master")

    page.get_by_test_id("code").click()
    page.get_by_test_id("code").fill(sku_code)

    page.get_by_role("combobox", name="Company").click()
    page.get_by_role("combobox", name="Company").fill(company_name)
    page.get_by_role("option", name=company_name).click()

    # Open matching SKU row
    page.get_by_label(sku_code).first.dblclick()

    # Wait for SKU detail area
    expect(
        page.get_by_role("tab", name="Barcodes", exact=True)
    ).to_be_visible()

    # Open Barcodes tab
    page.get_by_role("tab", name="Barcodes", exact=True).click()

    expect(
        page.get_by_text(f"Selected SKU Code: {sku_code}", exact=True)
    ).to_be_visible(timeout=10000)

    page.get_by_role("tab", name="Barcodes", exact=True).click()

    allowed_type_pattern = re.compile(
        r"^(" + "|".join(allowed_barcode_types) + r")$",
        re.IGNORECASE
    )

    barcode_type_cell = page.get_by_text(allowed_type_pattern).first
    expect(barcode_type_cell).to_be_visible(timeout=10000)

    barcode_row = barcode_type_cell.locator(
        "xpath=ancestor::*[@role='row'][1]"
    )

    expect(
        barcode_row.get_by_text(sku_code, exact=True)
    ).to_be_visible()

    barcode_type = barcode_row.get_by_role("gridcell").nth(1).inner_text().strip()
    barcode_value = barcode_row.get_by_role("gridcell").nth(2).inner_text().strip()

    return {
        "barcode_type": barcode_type,
        "barcode_value": barcode_value,
    }
    