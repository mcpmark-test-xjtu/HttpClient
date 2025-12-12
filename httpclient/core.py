"""
Core HTTP client functionality
"""
import json
import time
from dataclasses import dataclass
from typing import Any, Dict, Optional
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import urlencode


@dataclass
class Response:
    """
    HTTP response wrapper.
    
    Args:
        status_code: HTTP status code
        body: Response body as string
        headers: Response headers
        
    Example:
        >>> response = client.get("https://api.example.com/data")
        >>> response.status_code
        200
    """
    status_code: int
    body: str
    headers: Dict[str, str]
    
    def json(self) -> Any:
        """
        Parse response body as JSON.
        
        Returns:
            Parsed JSON data
            
        Raises:
            ValueError: If body is not valid JSON
        """
        return json.loads(self.body)
    
    @property
    def ok(self) -> bool:
        """Check if response is successful (2xx status)."""
        return 200 <= self.status_code < 300


class HttpClient:
    """
    A simple HTTP client with retry support.
    
    Args:
        base_url: Base URL for all requests
        timeout: Request timeout in seconds
        max_retries: Maximum number of retry attempts
        
    Example:
        >>> client = HttpClient("https://api.example.com")
        >>> response = client.get("/users")
    """
    
    def __init__(
        self,
        base_url: str = "",
        timeout: int = 30,
        max_retries: int = 3
    ):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.max_retries = max_retries
        self.default_headers = {
            "User-Agent": "HttpClient/0.1.0",
            "Accept": "application/json"
        }
    
    def get(self, url: str, headers: Optional[Dict[str, str]] = None) -> Response:
        """
        Make a GET request.
        
        Args:
            url: Request URL (relative or absolute)
            headers: Optional request headers
            
        Returns:
            Response object
        """
        return self._request("GET", url, headers=headers)
    
    def post(
        self,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> Response:
        """
        Make a POST request.
        
        Args:
            url: Request URL
            data: Request body data
            headers: Optional request headers
            
        Returns:
            Response object
        """
        return self._request("POST", url, data=data, headers=headers)
    
    def _build_url(self, url: str) -> str:
        """Build full URL from relative path."""
        if url.startswith(('http://', 'https://')):
            return url
        return f"{self.base_url}/{url.lstrip('/')}"
    
    def _request(
        self,
        method: str,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> Response:
        """
        Make an HTTP request with retry logic.
        
        Args:
            method: HTTP method
            url: Request URL
            data: Request body
            headers: Request headers
            
        Returns:
            Response object
        """
        full_url = self._build_url(url)
        request_headers = {**self.default_headers, **(headers or {})}
        
        body = None
        if data:
            body = json.dumps(data).encode('utf-8')
            request_headers["Content-Type"] = "application/json"
        
        last_error = None
        for attempt in range(self.max_retries + 1):
            try:
                req = Request(full_url, data=body, headers=request_headers, method=method)
                with urlopen(req, timeout=self.timeout) as resp:
                    return Response(
                        status_code=resp.status,
                        body=resp.read().decode('utf-8'),
                        headers=dict(resp.headers)
                    )
            except HTTPError as e:
                return Response(
                    status_code=e.code,
                    body=e.read().decode('utf-8') if e.fp else "",
                    headers=dict(e.headers) if e.headers else {}
                )
            except URLError as e:
                last_error = e
                if attempt < self.max_retries:
                    time.sleep(2 ** attempt)
        
        raise ConnectionError(f"Failed after {self.max_retries} retries: {last_error}")


def get(url: str, **kwargs) -> Response:
    """
    Convenience function for GET requests.
    
    Args:
        url: Request URL
        **kwargs: Additional arguments for HttpClient
        
    Returns:
        Response object
    """
    client = HttpClient()
    return client.get(url, **kwargs)


def post(url: str, data: Optional[Dict] = None, **kwargs) -> Response:
    """
    Convenience function for POST requests.
    
    Args:
        url: Request URL
        data: Request body
        **kwargs: Additional arguments
        
    Returns:
        Response object
    """
    client = HttpClient()
    return client.post(url, data=data, **kwargs)

