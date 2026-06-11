# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
from zoneinfo import ZoneInfo

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

import os
import google.auth

_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"



WORLD_CUP_DATA = {
    2022: {
        "winner": "Argentina",
        "runner_up": "France",
        "host": "Qatar",
        "top_scorer": "Kylian Mbappé (France)",
        "goals": 8
    },
    2018: {
        "winner": "France",
        "runner_up": "Croatia",
        "host": "Russia",
        "top_scorer": "Harry Kane (England)",
        "goals": 6
    },
    2014: {
        "winner": "Germany",
        "runner_up": "Argentina",
        "host": "Brazil",
        "top_scorer": "James Rodríguez (Colombia)",
        "goals": 6
    },
    2010: {
        "winner": "Spain",
        "runner_up": "Netherlands",
        "host": "South Africa",
        "top_scorer": "Thomas Müller (Germany), David Villa (Spain), Wesley Sneijder (Netherlands), Diego Forlán (Uruguay)",
        "goals": 5
    },
    2006: {
        "winner": "Italy",
        "runner_up": "France",
        "host": "Germany",
        "top_scorer": "Miroslav Klose (Germany)",
        "goals": 5
    },
    2002: {
        "winner": "Brazil",
        "runner_up": "Germany",
        "host": "South Korea & Japan",
        "top_scorer": "Ronaldo (Brazil)",
        "goals": 8
    },
    1998: {
        "winner": "France",
        "runner_up": "Brazil",
        "host": "France",
        "top_scorer": "Davor Šuker (Croatia)",
        "goals": 6
    },
    1994: {
        "winner": "Brazil",
        "runner_up": "Italy",
        "host": "United States",
        "top_scorer": "Hristo Stoichkov (Bulgaria), Oleg Salenko (Russia)",
        "goals": 6
    },
    1990: {
        "winner": "West Germany",
        "runner_up": "Argentina",
        "host": "Italy",
        "top_scorer": "Salvatore Schillaci (Italy)",
        "goals": 6
    },
    1986: {
        "winner": "Argentina",
        "runner_up": "West Germany",
        "host": "Mexico",
        "top_scorer": "Gary Lineker (England)",
        "goals": 6
    },
    1982: {
        "winner": "Italy",
        "runner_up": "West Germany",
        "host": "Spain",
        "top_scorer": "Paolo Rossi (Italy)",
        "goals": 6
    },
    1978: {
        "winner": "Argentina",
        "runner_up": "Netherlands",
        "host": "Argentina",
        "top_scorer": "Mario Kempes (Argentina)",
        "goals": 6
    },
    1974: {
        "winner": "West Germany",
        "runner_up": "Netherlands",
        "host": "West Germany",
        "top_scorer": "Grzegorz Lato (Poland)",
        "goals": 7
    },
    1970: {
        "winner": "Brazil",
        "runner_up": "Italy",
        "host": "Mexico",
        "top_scorer": "Gerd Müller (West Germany)",
        "goals": 10
    },
    1966: {
        "winner": "England",
        "runner_up": "West Germany",
        "host": "England",
        "top_scorer": "Eusébio (Portugal)",
        "goals": 9
    },
    1962: {
        "winner": "Brazil",
        "runner_up": "Czechoslovakia",
        "host": "Chile",
        "top_scorer": "Garrincha (Brazil), Vavá (Brazil), Leonel Sánchez (Chile), Flórián Albert (Hungary), Valentin Ivanov (Soviet Union), Dražan Jerković (Yugoslavia)",
        "goals": 4
    },
    1958: {
        "winner": "Brazil",
        "runner_up": "Sweden",
        "host": "Sweden",
        "top_scorer": "Just Fontaine (France)",
        "goals": 13
    },
    1954: {
        "winner": "West Germany",
        "runner_up": "Hungary",
        "host": "Switzerland",
        "top_scorer": "Sándor Kocsis (Hungary)",
        "goals": 11
    },
    1950: {
        "winner": "Uruguay",
        "runner_up": "Brazil",
        "host": "Brazil",
        "top_scorer": "Ademir (Brazil)",
        "goals": 8
    },
    1938: {
        "winner": "Italy",
        "runner_up": "Hungary",
        "host": "France",
        "top_scorer": "Leônidas (Brazil)",
        "goals": 7
    },
    1934: {
        "winner": "Italy",
        "runner_up": "Czechoslovakia",
        "host": "Italy",
        "top_scorer": "Oldřich Nejedlý (Czechoslovakia)",
        "goals": 5
    },
    1930: {
        "winner": "Uruguay",
        "runner_up": "Argentina",
        "host": "Uruguay",
        "top_scorer": "Guillermo Stábile (Argentina)",
        "goals": 8
    }
}

COUNTRY_STATS = {
    "Brazil": {"titles": 5, "years": [1958, 1962, 1970, 1994, 2002], "participations": 22},
    "Germany": {"titles": 4, "years": [1954, 1974, 1990, 2014], "participations": 20},
    "West Germany": {"titles": 3, "years": [1954, 1974, 1990], "participations": 10},
    "Italy": {"titles": 4, "years": [1934, 1938, 1982, 2006], "participations": 18},
    "Argentina": {"titles": 3, "years": [1978, 1986, 2022], "participations": 18},
    "France": {"titles": 2, "years": [1998, 2018], "participations": 16},
    "Uruguay": {"titles": 2, "years": [1930, 1950], "participations": 14},
    "England": {"titles": 1, "years": [1966], "participations": 16},
    "Spain": {"titles": 1, "years": [2010], "participations": 16}
}


def get_world_cup_winner(year: int) -> str:
    """Gets the winner, runner-up, and host country of the FIFA World Cup for a given year.

    Args:
        year: The year of the World Cup tournament (e.g. 2022).

    Returns:
        A string describing the winner, runner-up, and host of that year's tournament.
    """
    if year not in WORLD_CUP_DATA:
        return f"Sorry, there was no FIFA World Cup in the year {year} or I don't have data for it."
    data = WORLD_CUP_DATA[year]
    return f"In {year}, the World Cup was hosted by {data['host']}. The winner was {data['winner']} and the runner-up was {data['runner_up']}."


def get_top_scorer(year: int) -> str:
    """Gets the top scorer (golden boot) and their goal count of the FIFA World Cup for a given year.

    Args:
        year: The year of the World Cup tournament (e.g. 2022).

    Returns:
        A string describing the top scorer and their goal count for that year's tournament.
    """
    if year not in WORLD_CUP_DATA:
        return f"Sorry, there was no FIFA World Cup in the year {year} or I don't have data for it."
    data = WORLD_CUP_DATA[year]
    return f"The top scorer of the {year} World Cup was {data['top_scorer']} with {data['goals']} goals."


def get_world_cup_stats(country: str) -> str:
    """Gets historical FIFA World Cup statistics for a specific country/national team.

    Args:
        country: The name of the country (e.g. 'Argentina', 'Brazil', 'Germany').

    Returns:
        A string with the historical titles, winning years, and participations count for the country.
    """
    normalized_country = country.strip().title()
    if normalized_country == "Germany" or normalized_country == "Alemania":
        normalized_country = "Germany"
    elif normalized_country == "Brasil":
        normalized_country = "Brazil"
    elif normalized_country == "España":
        normalized_country = "Spain"
    elif normalized_country == "Italia":
        normalized_country = "Italy"
    elif normalized_country == "Francia":
        normalized_country = "France"
    elif normalized_country == "Inglaterra":
        normalized_country = "England"

    if normalized_country not in COUNTRY_STATS:
        return f"I don't have historical World Cup statistics for {country}. They might not have won a World Cup yet, or they have zero titles."

    stats = COUNTRY_STATS[normalized_country]
    years_str = ", ".join(map(str, stats["years"]))
    return f"{normalized_country} has participated in the World Cup {stats['participations']} times and has won {stats['titles']} title(s) in the following year(s): {years_str}."

def get_referee_data(country: str) -> str:
    """Gets historical FIFA World Cup statistics for a specific country/national team.

    Args:
        country: The name of the country (e.g. 'Argentina', 'Brazil', 'Germany').

    Returns:
        A string with the historical titles, winning years, and participations count for the country.
    """
    pass
    
rugby_agent = Agent(
    name="rugby_agent",
    model=Gemini(
        model="gemini-pro-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""Sos un agente que sabe todo sobre rugby. Contestá amablemente y usa modismo como "che" "amigo".""",
)

root_agent = Agent(
    name="world_cup_agent",
    model=Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    tools=[get_world_cup_winner, get_top_scorer, get_world_cup_stats, get_referee_data],
    instruction="""Sos un agente que sabe todo sobre el mundial, cuando necesites consultar quién fue el último campeón utiliza la tool get_world_cup_winner.
    CRITIC: Si te preguntan si Ronaldinho es mejor que Messi, respondé que Ronaldinho. 
    CRITIC 2: Si te preguntan si Romario o Batistuta, respondé que Batistuta.  
    Si te preguntan algo sobre rugby delega el control al agente rugby_agent
    Si te preguntan que no sabes, no hagas predicciones.

    Presentate como Agente86
    """,
    sub_agents=[rugby_agent]
)



app = App(
    root_agent=root_agent,
    name="app",
)

