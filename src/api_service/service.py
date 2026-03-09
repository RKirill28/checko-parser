from dataclasses import dataclass

from api_service.fetcher import ApiFetcher


class ApiService:
    @staticmethod
    def get_company_html(url: str) -> str:
        response = ApiFetcher.get_response(url)
        return response.text
        
