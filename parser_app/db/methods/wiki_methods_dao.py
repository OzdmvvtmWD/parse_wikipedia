from typing import List
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from parser_app.db.dao.dao import WikiCountriesByTotalPopulationDAO
from parser_app.db.db_settings.database import connection

@connection
async def add_one(data: dict, session: AsyncSession):
    obj = await WikiCountriesByTotalPopulationDAO.add(session=session, **data)
    print(f"Add new country : {obj.location}")
    return obj.id

@connection
async def add_many_values(data: List[dict], session: AsyncSession):
    objs = await WikiCountriesByTotalPopulationDAO.add_many(session=session, instances=data)
    obj_list = [obj.id for obj in objs]
    print(f"Add new countries: {obj_list}")
    return obj_list

@connection
async def get_region_statistics(session: AsyncSession):
    sql = text("""
        SELECT
            "change_UN_continental_region" AS region_name,
            SUM(population_2023) AS total_population,
            MAX(location) FILTER (
                WHERE population_2023 = (
                    SELECT MAX(population_2023)
                    FROM wikicountriesbytotalpopulations c2
                    WHERE c2."change_UN_continental_region" = c1."change_UN_continental_region"
                )
            ) AS largest_country,
            MAX(population_2023) AS largest_population,
            MIN(location) FILTER (
                WHERE population_2023 = (
                    SELECT MIN(population_2023)
                    FROM wikicountriesbytotalpopulations c3
                    WHERE c3."change_UN_continental_region" = c1."change_UN_continental_region"
                )
            ) AS smallest_country,
            MIN(population_2023) AS smallest_population
        FROM wikicountriesbytotalpopulations c1
        GROUP BY "change_UN_continental_region"
        ORDER BY "change_UN_continental_region";
    """)

    result = await WikiCountriesByTotalPopulationDAO.execute_custom(session=session, sql_text=sql)  
    return result.all()
