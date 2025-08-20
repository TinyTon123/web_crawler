import asyncio
import aiohttp
from urllib.parse import urljoin, urlparse, urlunparse

from bs4 import BeautifulSoup


def normalize_url(input_url) -> str:
    url_parsed = urlparse(input_url)._replace(scheme='')
    return urlunparse(url_parsed).strip('/')


def get_urls_from_html(html, base_url) -> list[str]:
    soup = BeautifulSoup(html, 'html.parser')
    result = []
    for link in soup.find_all('a'):
        url = link.get('href')
        result.append(urljoin(base_url, url))
    return result


class AsyncCrawler:

    def __init__(
            self,
            base_domain: str,
            max_concurrency: int,
            max_pages: int
        ):
        self.base_domain = urlparse(base_domain).netloc
        self.base_url = base_domain
        self.pages = {}
        self.lock = asyncio.Lock()
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = None
        self.max_pages = max_pages

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if normalized_url in self.pages:
                print(
                    f"Ссылка {normalized_url} уже посчитана. "
                    "Перехожу к следующей."
                )
                self.pages[normalized_url] += 1
                return False
            else:
                self.pages[normalized_url] = 1
                return True
    
    async def get_html(self, url):
        async with self.session.get(url) as response:
            try:
                if response.status >= 400:
                    return "Ошибка клиента или сервера"
                if "text/html" not in response.headers["Content-Type"]:
                    return "Ошибка: тип контента не text/html."
            except Exception:
                return "Произошла какая-то ошибка"
            
            return await response.text()

    async def crawl_page(self, current_url=None):
        if len(self.pages) >= self.max_pages:
            return self.pages
        if current_url is None:
            current_url = self.base_url
        current_url_domain = urlparse(current_url).netloc
        if current_url_domain != self.base_domain:
            print(
                f"Домен ссылки {current_url} не совпадает "
                f"с базовым — {self.base_domain}. Перехожу к следующей."
            )
            return
        current_url_normalized = normalize_url(current_url)
        if not await self.add_page_visit(current_url_normalized):
            return
        async with self.semaphore:
            print(f"Получаю HTML-код страницы {current_url}.")
            html = await self.get_html(current_url)
            print(f"Достаю ссылки из HTML-кода страницы {current_url}.")
            urls = get_urls_from_html(html, self.base_url)
            print(f"Ссылок в HTML-коде страницы {current_url} — {len(urls)}.")

        tasks = [asyncio.create_task(self.crawl_page(url)) for url in urls]
        await asyncio.gather(*tasks)

    async def crawl(self):
        await self.crawl_page()
        return self.pages


async def crawl_site_async(base_domain, max_concurrency, max_pages):
    async with AsyncCrawler(
        base_domain, max_concurrency, max_pages
    ) as async_crawler:
        return await async_crawler.crawl()