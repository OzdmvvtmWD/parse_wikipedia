import asyncio
import os
from parser_app.scripts.parser.wiki_parser import WikiParser
from parser_app.scripts.parser.statisticstimes_parse import StatisticstimesParser

from parser_app.db.methods.wiki_methods_dao import add_many_values

URL = os.getenv('URL')

async def main():
        try:
        
            parser = None
            # which_parser = os.getenv('PARSER')
        
            parser = WikiParser()


            if not parser:
                return None
           
            html = await parser.get_html(URL)
            result = await parser.beauty_soup_extractor(html)
            print(result)
            contries = await add_many_values(result)
            print(len(contries))
            print('==='*20)
        except Exception as e:
            print(e)



if __name__ == '__main__':
    asyncio.run(main())
