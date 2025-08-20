import asyncio
import re
import sys

from crawl import crawl_site_async


def is_positive_integer(value):
    return value.isdigit() and value != "0"

def print_report(pages, base_url):
    report = f"""
=============================
  REPORT for {base_url}
=============================\n
"""
    pages_sorted = sorted(pages.items(), key=lambda x: (-x[1], x[0]))
    for url, cnt in pages_sorted:
        report += f"Found {cnt} internal links to {url}\n"
    print(report)

async def main_async(*args):
    num_of_args = len(args)
    if num_of_args < 4:
        print(
            "Указаны не все параметры. "
            "Требуются: домен, max_concurrency, max_pages"
        )
        sys.exit(1)
    elif num_of_args > 4:
        print("Слишком много аргументов, должно быть 4.")
        sys.exit(1)
    else:
        regex = r"^(?:https?:\/\/)?(?:www\.)?(?:[\w\-]+\.)+[\w\-]+\/?$"
        if not re.match(regex, args[1]):
            print(
                f"Домен {args[1]} не соответствует "
                "ни одному допустимому шаблону."
            )
            sys.exit(1)
        if not (is_positive_integer(args[2]) and is_positive_integer(args[3])):
            print(
                "Убедитесь, что параметры max_concurrency и max_pages "
                "— целые положительные числа."
            )
            sys.exit(1)
        print(f"Начинаю исследовать домен {args[1]}")

    pages = await crawl_site_async(args[1], int(args[2]), int(args[3]))
    print_report(pages, args[1])


if __name__ == "__main__":
    asyncio.run(main_async(*sys.argv))
