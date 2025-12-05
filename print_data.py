import asyncio
import os
from parser_app.db.methods.wiki_methods_dao import get_region_statistics

URL = os.getenv('URL')

async def main():
    result = None
    which_parser = os.getenv('PARSER')
    print(f"Using parser: {which_parser}")
   
    result = await get_region_statistics()

    if not result:
        print("No data found.")
        return None
    
    for row in result:
        region_name = row.region_name or "n/a"
        total_population = row.total_population or 0
        largest_country = row.largest_country or "n/a"
        largest_population = row.largest_population or 0
        smallest_country = row.smallest_country or "n/a"
        smallest_population = row.smallest_population or 0

        print(f"Region: {region_name}")
        print(f"Total population: {total_population}")
        print(f"Largest country: {largest_country}")
        print(f"Largest population: {largest_population}")
        print(f"Smallest country: {smallest_country}")
        print(f"Smallest population: {smallest_population}")
        print("-" * 30)

if __name__ == '__main__':
    asyncio.run(main())
