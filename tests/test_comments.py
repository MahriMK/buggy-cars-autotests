import re
from playwright.sync_api import expect

def test_view_more_opens_model_page(make_page, page):
    make_page.open()
    make_page.table.rows.first.get_by_role('link', name='View more').click()
    expect(page).to_have_url(re.compile(r"/model/"))