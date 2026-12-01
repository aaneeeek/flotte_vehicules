"""Client HTTP vers le serveur du Super Administrateur (adresse IP:port)."""
import httpx


class ApiError(Exception):
    pass


class ApiClient:
    def __init__(self, host: str, port: int):
        self.base = f"http://{host}:{port}"
        self.token: str | None = None
        self.http = httpx.Client(timeout=5)

    def _req(self, method: str, path: str, **kw):
        headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}
        try:
            r = self.http.request(method, self.base + path, headers=headers, **kw)
        except httpx.HTTPError as e:
            raise ApiError(f"Serveur injoignable ({self.base})") from e
        if r.status_code >= 400:
            try:
                raise ApiError(r.json().get("detail", r.text))
            except ValueError:
                raise ApiError(r.text)
        return r.json()

    def health(self):
        return self._req("GET", "/health")

    def login(self, username: str, password: str) -> dict:
        d = self._req("POST", "/auth/login", json={"username": username, "password": password})
        self.token = d["token"]
        return d["user"]

    def get(self, path: str):
        return self._req("GET", path)

    def post(self, path: str, body: dict):
        return self._req("POST", path, json=body)

    def put(self, path: str, body: dict):
        return self._req("PUT", path, json=body)

    def delete(self, path: str):
        return self._req("DELETE", path)

    def patch(self, path: str):
        return self._req("PATCH", path)
