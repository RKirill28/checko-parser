import requests
import random
import time


class ApiFetcherError(Exception):
    """Ошибка в работе ApiFetcher"""

class ApiFetcher:
    _wait = random.uniform(1.0, 3.5)
 
    @classmethod
    def get_response(cls, url: str) -> requests.Response:
        time.sleep(cls._wait)
        cls._wait = random.uniform(1.0, 3.5)
        try:
            res = requests.get(url)
            raise res.raise_for_status()
            return res
        except Exception as e:
            raise ApiFetcherError(
                err
            )

