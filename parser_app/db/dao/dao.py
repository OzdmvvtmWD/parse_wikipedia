from parser_app.db.dao.base import BaseDAO
from parser_app.db.models import StatisticstimesCountriesByTotalPopulation, WikiCountriesByTotalPopulation


class WikiCountriesByTotalPopulationDAO(BaseDAO):
    model = WikiCountriesByTotalPopulation


class StatisticstimesCountriesByTotalPopulationDAO(BaseDAO):
    model = StatisticstimesCountriesByTotalPopulation


# class CountriesByTotalPopulationDAO(BaseDAO):
#     model = CountriesByTotalPopulation
