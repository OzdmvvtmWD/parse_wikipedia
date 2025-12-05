from bs4 import BeautifulSoup
from parser_app.scripts.parser.abstract_parser import AbstractParser



class WikiParser(AbstractParser):

    async def beauty_soup_extractor(self, html:str):
        data = []
        soup = BeautifulSoup(html, 'html.parser')
        caption_text = 'List of countries and inhabited territories by total population. United Nations'

        table = None

        try:

            for t in soup.find_all('table'):
                cap = t.find('caption')
                if cap and  cap.get_text(strip=True).lower() == caption_text.strip().lower():
                    table = t
        
        except AttributeError as e :
            print(f'[Error] code error is: {e}')


        try:
            rows = [tr for tr in table.find_all('tr')]
            headers = [r.get_text(strip=True).lower() for r in rows[0].find_all('th')]

            for row in rows[2:]:
                raw_dt = {}
                for i, cell in enumerate(row.find_all('td')):
                    
                    raw_dt[headers[i]] = cell.get_text(strip=True).lower()
                    if raw_dt[headers[i]] == 'world':
                        continue

                dt = await self.mapper_to_db(raw_dt)
                data.append(dt)

        except Exception as e:
            print(f'[Error] code error when extract table: {e}')

        return data
    
    async def _str_to_int(self, value:str):
        if value == 'n/a':
            return 0
        return int(value.replace(',', ''))
    

    async def mapper_to_db(self, data):
        dt = {}
        dt['location'] = data['location'].split('(')[0].split('[')[0]
        dt['population_2022'] = await self._str_to_int(data['population(1 july 2022)'])
        dt['population_2023'] = await self._str_to_int(data['population(1 july 2023)'])
        dt['change_UN_continental_region']= data['un continental region[1]']
        dt['UN_statistical_subregion'] = data['un statistical subregion[1]']
        
        return dt

