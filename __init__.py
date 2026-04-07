from abc import ABC, abstractmethod
from typing import Dict, Any

import requests
import json

from Spiellogik.Farbcode import Farbcode


class RemoteService(ABC):

    @abstractmethod
    def start_neues_spiel(self, game_id: int, gamerid: str, positions: int, colors: int) -> Dict[str, Any]:
        pass

    @abstractmethod
    def send_rateversuch(self, game_id: int, gamerid: str, positions: int, colors: int, versuch: str) -> Dict[str, Any]:
        #sendet rateversuch an server als liste von zahlen
        pass


class RemoteHTTPService(RemoteService):

    def __init__(self, ip_adresse: str, port: int):
        self.base_url = f"http://{ip_adresse}:{port}"


    def start_neues_spiel(self, game_id: int, gamerid: str, positions: int, colors: int) -> Dict[str, Any]:
        data = {
            "gameid": 0,
            "gamerid": gamerid,
            "positions": positions,
            "colors": colors,
            "value": ""
        }

        json_text = json.dumps(data)

        try:
            response = requests.post(
                f"{self.base_url}", #geändert bei Netzwerktest, /game/start entfernt
                json=data)
            #response.raise_for_status()

            print(f"Start request to: {self.base_url}")
            print(f"Data: {data}")

            response_json_data = response.json()

            if response.status_code == 200:
                print("\nRequest erfolgreich gesendet")
                print("Gesendet: ", json_text)
                print("Antwort: ", response_json_data, "\n")

                return response.json()

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"RemoteHTTPService Fehler: {e}")

        except ValueError as e:
            raise RuntimeError(f"Antwortet war kein gültiges JSON: {e}")


    def send_rateversuch(self, game_id: int, gamerid: str, positions: int, colors: int, versuch: str) -> Dict[str, Any]:
        data = {
            "gameid": int(game_id),
            "gamerid": gamerid,
            "positions": positions,
            "colors": colors,
            "value": versuch
        }

        json_text = json.dumps(data)

        try:
            response = requests.post(
                f"{self.base_url}",
                json=data)

            print(f"Guess request to: {self.base_url}")
            print(f"Data: {data}")

            if response.status_code != 200:
                raise RuntimeError(f"Server-Fehler {response.status_code}")

            return response.json()

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"RemoteHTTPService Fehler: {e}")

        except ValueError as e:
            raise RuntimeError(f"Antwortet war kein gültiges JSON: {e}")


#service = RemoteHTTPService("localhost", 8080)

#response = service.verbindung_herstellen( gameid=1, gamerid="player1", positions=4, colors=6, value="some_value" )
