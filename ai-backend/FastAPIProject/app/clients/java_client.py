import httpx
from typing import Any

JAVA_BASE_URL = "http://127.0.0.1:8080"


class JavaClient:

    def __init__(self, base_url: str = JAVA_BASE_URL):
        self.base_url = base_url.rstrip("/")

    async def request(
            self,
            method: str,
            path: str,
            token: str,
            params: dict[str, Any] | None = None,
            json: Any | None = None
    ) -> Any:

        async with httpx.AsyncClient(timeout=10.0) as client:

            response = await client.request(
                method=method,
                url=f"{self.base_url}/{path.lstrip('/')}",
                headers={
                    "token": token
                },
                params=params,
                json=json
            )

            response.raise_for_status()

            if not response.content:
                return None

            return response.json()