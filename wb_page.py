class WildberriesPage:
    def __init__(self, page):
        self.page = page
        self.search_input = page.locator("#searchInput")

    def open(self):
        self.page.goto("https://www.wildberries.ru/")
        self.page.wait_for_timeout(4000) # Ждем загрузки

    def search_for(self, text):
        self.search_input.fill(text)
        self.search_input.press("Enter")
        self.page.wait_for_timeout(5000) # Ждем результатов