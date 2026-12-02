from playwright.sync_api import sync_playwright

def test_wb_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        
        page.set_default_timeout(60000) 
        
        print("Открываю Wildberries...")
        page.goto("https://www.wildberries.ru/")
        (page.wait_for_timeout(30))
        from playwright.sync_api import sync_playwright

def test_wb_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        page.set_default_timeout(60000) 
        
        print("Открываю Wildberries...")
        page.goto("https://www.wildberries.ru/")
        
    
        print("Ждем загрузки...")
        page.wait_for_timeout(10000)
        
        print("Ищу строку поиска...")
        search_input = page.locator("#searchInput")
        
        print("Ввожу 'ноутбук'...")
        search_input.fill("ноутбук")
        
        search_input.press("Enter")
        
        print("Жду результаты...")
        page.wait_for_timeout(5000)
        
        print(f"Текущий URL: {page.url}")
        
        if "search" in page.url or "catalog" in page.url:
            print("✅ Тест пройден! Мы на странице поиска.")
        else:
            print("❌ Тест упал! Мы остались на главной.")
            
        page.wait_for_timeout(3000)
        browser.close()

test_wb_search()