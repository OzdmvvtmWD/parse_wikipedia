from typing import List
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from parser_app.db.dao.dao import StatisticstimesCountriesByTotalPopulationDAO
from parser_app.db.db_settings.database import connection

@connection
async def add_one(data: dict, session: AsyncSession):
    obj = await StatisticstimesCountriesByTotalPopulationDAO.add(session=session, **data)
    print(f"Add new country : {obj.location}")
    return obj.id

@connection
async def add_many_values(data: List[dict], session: AsyncSession):
    objs = await StatisticstimesCountriesByTotalPopulationDAO.add_many(session=session, instances=data)
    obj_list = [obj.id for obj in objs]
    print(f"Add new countries: {obj_list}")
    return obj_list

@connection
async def get_region_statistics(session: AsyncSession):
    sql = text("""
        WITH max_min AS (
            SELECT
                continent AS region_name,
                MAX(population_2025) AS largest_population,
                MIN(population_2025) AS smallest_population
            FROM statisticstimes_countries_by_total_population
            GROUP BY continent
        )
        SELECT
            s.continent AS region_name,
            SUM(s.population_2025) AS total_population,
            MAX(s.location) FILTER (WHERE s.population_2025 = m.largest_population) AS largest_country,
            m.largest_population,
            MAX(s.location) FILTER (WHERE s.population_2025 = m.smallest_population) AS smallest_country,
            m.smallest_population
        FROM statisticstimes_countries_by_total_population s
        JOIN max_min m ON s.continent = m.region_name
        GROUP BY s.continent, m.largest_population, m.smallest_population
        ORDER BY total_population DESC;
    """)

    result = await StatisticstimesCountriesByTotalPopulationDAO.execute_custom(sql)
    return result.all()