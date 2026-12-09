class RatingTable:

    def __init__(self, page, columns):
        self.page = page
        self.columns = columns
        self.root = page.locator("table.cars")
        self.rows = self.root.locator("tbody tr")

    def click_header(self, column):
        self.root.locator("thead th a", has_text=column).click()

    def sort_by(self, column):
        with self.page.expect_response(lambda response: "orderby=" in response.url.lower()):
            self.click_header(column)

    def column_values(self, column):
        self.rows.first.wait_for()
        position = self.columns[column]
        return self.rows.locator(f"td:nth-child({position})").all_inner_texts()
    
