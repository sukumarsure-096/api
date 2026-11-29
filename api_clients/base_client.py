import logging
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Inreal time we use logg instead of print to check enta time ki request vellindhi and enta time pattindhi ani html and terminal lo chupisthundhi
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class BaseClient:
    def __init__(self, base_url: str, retries: int = 3, backoff_factor: float = 0.5):
        self.base_url = base_url.rstrip("/") #baseurl lo lastlo / vunte .rstrip dhani remove chesthundhi endhuku ante '//' error rakunda
        self.session = requests.Session()
        #requests.get ->  prathi new requests vala connection open and close avuthundhi so tests delay avuthundhi
        #request.session -> one connection tho ani test cases run avuthunai so test speed ga complete avuthai 
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        # prathi api call ki manam json data ni send chesthunam and response expect chesthunam

        # Retry Strategy Setup
        retry_strategy = Retry(
            total=retries,                                # మొత్తం ఎన్నిసార్లు రీట్రై చేయాలి (3 సార్లు)
            backoff_factor=backoff_factor,                # ప్రతి ప్రయత్నం మధ్య గ్యాప్ (0.5s, 1s, 2s)
            status_forcelist=[429, 500, 502, 503, 504],   # ఈ స్టేటస్ కోడ్స్ వస్తేనే రీట్రై చేస్తుంది
            allowed_methods=["HEAD", "GET", "OPTIONS", "PUT", "DELETE"] # POST సేఫ్టీ కోసం ఎక్స్‌క్లూడ్ చేశాం POST రీట్రై అయితే డేటాబేస్‌లో డూప్లికేట్ రికార్డ్స్ క్రియేట్ అయ్యే ప్రమాదం ఉంటుంది!)
        )

        #Below 3 lines retry ayena tharuvatha request.session() ki link chyeadaniki use chestham
        adapter = HTTPAdapter(max_retries=retry_strategy)
        #requests లైబ్రరీలో నెట్‌వర్క్ కనెక్షన్లను హ్యాండిల్ చేసే ఇంజిన్‌ను HTTPAdapter అంటారు.
        #• మనం పైన రాసిన రూల్స్ (retry_strategy: 3 సార్లు రీట్రై చేయాలి, 0.5 సెకన్లు గ్యాప్ ఇవ్వాలి) అన్నింటినీ ఈ HTTPAdapter లోపల పెట్టి ఒక ప్యాకేజీలా తయారు చేస్తున్నాము.

        self.session.mount("https://", adapter) #https:// tho start aye ee url ki request pamina pina vunna adapter nunchi send cheyamani chepthunam
        self.session.mount("http://", adapter) #http:// tho start aye ee url ki request pamina pina vunna adapter nunchi send cheyamani chepthunam

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response: #**kwargs -> json payload, params, headers ni request ki send avuthai
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info(f"REQUEST: {method} {url}")

        response = self.session.request(method=method, url=url, **kwargs)

        logger.info(f"RESPONSE: {response.status_code} ({response.elapsed.total_seconds():.2f}s)") #response.elapsed.total_seconds() api response time check chesthundhi
        return response

    def get(self, endpoint: str, **kwargs) -> requests.Response:  # vere chota self.get ani call chesthe get request ni call chesthundhi
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("DELETE", endpoint, **kwargs)


'''
import logging
import requests

# Inreal time we use logg instead of print to check enta time ki request vellindhi and enta time pattindhi ani html and terminal lo chupisthundhi
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s") 
logger = logging.getLogger(__name__)


class BaseClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/") #baseurl lo lastlo / vunte .rstrip dhani remove chesthundhi endhuku ante '//' error rakunda
        self.session = requests.Session() 
        #requests.get ->  prathi new requests vala connection open and close avuthundhi so tests delay avuthundhi
        #request.session -> one connection tho ani test cases run avuthunai so test speed ga complete avuthai 
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        # prathi api call ki manam json data ni send chesthunam and response expect chesthunam  adhi headers lo update avuthundhi 

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response: #**kwargs -> json payload, params, headers ni request ki send avuthai
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info(f"REQUEST: {method} {url}")

        response = self.session.request(method=method, url=url, **kwargs)

        logger.info(f"RESPONSE: {response.status_code} ({response.elapsed.total_seconds():.2f}s)") #response.elapsed.total_seconds() api response time check chesthundhi
        return response

    def get(self, endpoint: str, **kwargs) -> requests.Response: # vere chota self.get ani call chesthe get request ni call chesthundhi
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        return self._request("DELETE", endpoint, **kwargs)
'''