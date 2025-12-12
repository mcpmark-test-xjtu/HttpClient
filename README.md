# HttpClient

A simple HTTP request library for Python.

## Features

- GET and POST requests
- Automatic retry with exponential backoff
- JSON response parsing
- Configurable timeout

## Installation

```bash
pip install -e .
```

## Usage

```python
from httpclient import HttpClient, get

# Using client
client = HttpClient("https://api.example.com")
response = client.get("/users")
print(response.json())

# Using convenience function
response = get("https://api.example.com/data")
if response.ok:
    print(response.body)
```

## API Reference

- `HttpClient.get(url)` - Make GET request
- `HttpClient.post(url, data)` - Make POST request
- `Response.json()` - Parse response as JSON
- `Response.ok` - Check if response is successful

## License

MIT License

