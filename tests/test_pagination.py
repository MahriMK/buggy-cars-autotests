import pytest
import re
from playwright.sync_api import expect

def test_next_button_opens_page_2(overall_rating_page):
    overall_rating_page.open()
    overall_rating_page.pagination.next()
    expect(overall_rating_page.pagination.page_info).to_contain_text('page 2 of 5')

@pytest.mark.xfail(raises=AssertionError, reason='BUG-012: Next button stays active on the last page')
def test_next_on_last_page_stays_on_last_page(overall_rating_page):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    for page_number in range(2,6):
        pagination.next()
        expect(pagination.page_info).to_contain_text(f"page {page_number} of 5")
    pagination.next()
    expect(pagination.page_info).to_contain_text('page 5 of 5')

def test_previous_button_returns_to_page_1(overall_rating_page):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.next()
    expect(pagination.page_info).to_contain_text("page 2 of 5")
    pagination.previous()
    expect(pagination.page_info).to_contain_text("page 1 of 5")

def test_previous_button_is_disabled_on_first_page(overall_rating_page):
    overall_rating_page.open()
    expect(overall_rating_page.pagination.previous_button).to_have_class(re.compile(r'\bdisabled\b'))

@pytest.mark.parametrize("page_number", [2, 3, 4])
def test_manual_page_input_opens_selected_page(overall_rating_page, page_number):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(page_number)
    expect(pagination.page_info).to_contain_text(f'page {page_number} of 5')

@pytest.mark.xfail(raises=AssertionError, reason="BUG-010: boundary pages 1 and 5 are not opened by manual input")
@pytest.mark.parametrize('page_number', [1,5])
def test_manual_input_of_boundary_page_opens_it(overall_rating_page, page_number):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(3)
    expect(pagination.page_info).to_contain_text('page 3 of 5')
    pagination.go_to_page(page_number)
    expect(pagination.page_info).to_contain_text(f'page {page_number} of 5')

@pytest.mark.parametrize('page_number', [0, -1, -2, -3])
def test_manual_input_below_range_opens_first_page(overall_rating_page, page_number):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(3)
    expect(pagination.page_info).to_contain_text("page 3 of 5")
    pagination.go_to_page(page_number)
    expect(pagination.page_info).to_contain_text('page 1 of 5')

@pytest.mark.xfail(raises=AssertionError, reason="BUG-011: page number above the maximum opens an empty page")
def test_manual_input_above_range_opens_last_page(overall_rating_page):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(3)
    expect(pagination.page_info).to_contain_text('page 3 of 5')
    pagination.go_to_page(22)
    expect(pagination.page_info).to_contain_text('page 5 of 5')

@pytest.mark.xfail(raises=AssertionError, reason="BUG-013: Next after manual input opens a wrong page (31 instead of 4)")
def test_next_after_manual_input_opens_next_page(overall_rating_page):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(3)
    expect(pagination.page_info).to_contain_text('page 3 of 5')
    pagination.next()
    expect(pagination.page_info).to_contain_text("page 4 of 5")

@pytest.mark.parametrize('value', ['abc', '@#', ''], ids=['letters', 'special-chars', ''])
def test_manual_input_of_invalid_value_keeps_current_page(overall_rating_page, value):
    pagination = overall_rating_page.pagination
    overall_rating_page.open()
    pagination.go_to_page(3)
    expect(pagination.page_info).to_contain_text("page 3 of 5")
    pagination.go_to_page(value)
    expect(pagination.page_info).to_contain_text('page 3 of 5')

