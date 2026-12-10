import pytest

def test_sort_by_votes_is_descending(overall_rating_page):
    table = overall_rating_page.table
    overall_rating_page.open()
    table.sort_by("Votes")
    votes = [int(value) for value in table.column_values("Votes")]
    assert votes == sorted(votes, reverse=True)

@pytest.mark.parametrize("column", ["Make", "Model"], ids=["TC-066-make", "TC-067-model"])
def test_sort_by_text_column_is_alphabetical(overall_rating_page, column):
    table = overall_rating_page.table
    overall_rating_page.open()
    table.sort_by(column)
    values = table.column_values(column)
    assert values == sorted(values, key=str.lower)

def test_sort_by_engine_is_ascending(overall_rating_page):
    table = overall_rating_page.table
    overall_rating_page.open()
    table.sort_by("Engine")
    engines = [float(value.replace("l", "")) for value in table.column_values("Engine")]
    assert engines == sorted(engines)

@pytest.mark.xfail(raises=AssertionError, reason="BUG-019: Rank is sorted as text (1, 10, 11...)")
def test_sort_by_rank_is_ascending(overall_rating_page):
    table = overall_rating_page.table
    overall_rating_page.open()
    table.sort_by("Rank")
    ranks = [int(value) for value in table.column_values("Rank")]
    assert ranks == [1, 2, 3, 4, 5]

@pytest.mark.xfail(raises=AssertionError, reason="BUG-016: sorting by Model does nothing on the make page")
def test_make_page_sort_by_model_is_alphabetical(make_page):
    table = make_page.table
    make_page.open()
    table.click_header("Model")
    values = table.column_values("Model")
    assert values == sorted(values, key=str.lower)

@pytest.mark.xfail(raises=AssertionError, reason="BUG-018: sorting by Votes is random on the make page")
def test_make_page_sort_by_votes_is_descending(make_page):
    table = make_page.table
    make_page.open()
    table.sort_by("Votes")
    votes = [int(value) for value in table.column_values("Votes")]
    assert votes == sorted(votes, reverse=True)