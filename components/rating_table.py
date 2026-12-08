class RatingTable:
    COLUMNS = {"Make": 2, "Model": 3, "Rank": 4, "Votes": 5, "Engine": 6}

    def __init__(self, page):
        self.page = page
        self.root = page.locator("table.cars")
        self.rows = self.root.locator("tbody tr")

    def sort_by(self, column):
        with self.page.expect_response(lambda response: "orderBy=" in response.url):
            self.root.locator("thead th a", has_text=column).click()

    def column_values(self, column):
        self.rows.first.wait_for()
        position = self.COLUMNS[column]
        return self.rows.locator(f"td:nth-child({position})").all_inner_texts()
    
