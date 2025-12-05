from bs4 import BeautifulSoup
from parser_app.scripts.parser.abstract_parser import AbstractParser



class StatisticstimesParser(AbstractParser):

    async def beauty_soup_extractor(self, html:str):
        data = []
        soup = BeautifulSoup(html, 'html.parser')
        table = soup.find('table', id="table_id")
        print(table)

        return data
    
    async def _str_to_int(self, value:str):
        if value == 'n/a':
            return 0
        
        return int(value.replace(',', ''))
    

    async def mapper_to_db(self, data):
        dt = {}
        dt['location'] = data['Country/Region'].split('(')[0].split('[')[0].strip()
        dt['population_2024'] = await self._str_to_int(data['2024'])
        dt['population_2025'] = await self._str_to_int(data['2025'])
        dt['share_percent'] = float(data['Share (%)']) if data['Share (%)'] != 'n/a' else 0
        dt['change_number'] = await self._str_to_int(data['Change'])
        dt['continent'] = data['Continent']
        return dt


