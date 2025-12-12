"""
Tests for core HTTP client functionality
"""
import unittest
from unittest.mock import patch, MagicMock
from httpclient import HttpClient, Response, get, post


class TestResponse(unittest.TestCase):
    """Tests for Response class"""
    
    def test_response_creation(self):
        """Test response can be created"""
        resp = Response(status_code=200, body='{"key": "value"}', headers={})
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.ok)
    
    def test_response_json(self):
        """Test JSON parsing"""
        resp = Response(status_code=200, body='{"name": "test"}', headers={})
        data = resp.json()
        self.assertEqual(data["name"], "test")
    
    def test_response_ok(self):
        """Test ok property for different status codes"""
        self.assertTrue(Response(200, "", {}).ok)
        self.assertTrue(Response(201, "", {}).ok)
        self.assertFalse(Response(400, "", {}).ok)
        self.assertFalse(Response(500, "", {}).ok)


class TestHttpClient(unittest.TestCase):
    """Tests for HttpClient class"""
    
    def test_client_creation(self):
        """Test client initialization"""
        client = HttpClient("https://api.example.com", timeout=60)
        self.assertEqual(client.base_url, "https://api.example.com")
        self.assertEqual(client.timeout, 60)
    
    def test_build_url_relative(self):
        """Test URL building with relative path"""
        client = HttpClient("https://api.example.com")
        url = client._build_url("/users")
        self.assertEqual(url, "https://api.example.com/users")
    
    def test_build_url_absolute(self):
        """Test URL building with absolute path"""
        client = HttpClient("https://api.example.com")
        url = client._build_url("https://other.com/data")
        self.assertEqual(url, "https://other.com/data")


class TestConvenienceFunctions(unittest.TestCase):
    """Tests for convenience functions"""
    
    @patch.object(HttpClient, 'get')
    def test_get_function(self, mock_get):
        """Test get() convenience function"""
        mock_get.return_value = Response(200, '{}', {})
        resp = get("https://example.com")
        self.assertEqual(resp.status_code, 200)


if __name__ == "__main__":
    unittest.main()

