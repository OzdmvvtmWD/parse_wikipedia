from sqlalchemy import BigInteger, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from parser_app.db.db_settings.database import Base, uniq_str_an


class WikiCountriesByTotalPopulation(Base):
    location: Mapped[uniq_str_an]
    population_2022: Mapped[int| None] = mapped_column(BigInteger, nullable=True)
    population_2023: Mapped[int| None] = mapped_column(BigInteger, nullable=True)
    change_UN_continental_region: Mapped[str | None]
    UN_statistical_subregion: Mapped[str | None]

class StatisticstimesCountriesByTotalPopulation(Base):
    location: Mapped[uniq_str_an] 
    population_2024: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    population_2025: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    share_percent: Mapped[float | None] 
    change_number: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    continent: Mapped[str | None]