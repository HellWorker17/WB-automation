from wb_page import WildberriesPage

def test_wb_search(page):
    wb_page = WildberriesPage(page)
    wb_page.open()
    wb_page.search_for("ноутбук")
    
    # Проверяем, что URL изменился (мы на странице поиска)
    assert "search" in page.url or "catalog" in page.url