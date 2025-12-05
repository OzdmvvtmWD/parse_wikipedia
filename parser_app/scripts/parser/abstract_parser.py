from abc import ABC, abstractmethod
from playwright.async_api import async_playwright

class AbstractParser(ABC):
   
    
    async def get_html(self, url: str):
        browser = None
        html_content = None
        try:
            async with async_playwright() as p:
                browser = await p.firefox.launch(headless=True)
                page = await browser.new_page()
                await page.goto(url)
                html_content = await page.content()

        except Exception as e:
            print(f"Error in get(): {e}")

        finally:
            if browser:
                await browser.close()

        return html_content
            
 
       
    @abstractmethod
    def beauty_soup_extractor(self, html: str):
        pass


    @abstractmethod
    def mapper_to_db(self):
        pass
