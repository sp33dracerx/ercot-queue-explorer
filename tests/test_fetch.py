"""Response boundaries using a simulated streaming upstream, not live evidence."""
import sys
import unittest
from pathlib import Path
import httpx
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from refresh import fetch

class Stream(httpx.SyncByteStream):
    def __init__(self):
        self.consumed = 0
        self.closed = False
    def __iter__(self):
        for chunk in (b'a' * 13_000_000, b'b' * 13_000_000, b'never read'):
            self.consumed += 1
            yield chunk
    def close(self):
        self.closed = True

class FetchTests(unittest.TestCase):
    def test_oversize_stops_before_consuming_remainder(self):
        stream = Stream()
        with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, stream=stream))) as c:
            with self.assertRaisesRegex(ValueError, 'Response too large'):
                fetch(c, 'https://www.ercot.com/test')
        self.assertEqual(stream.consumed, 2)
        self.assertTrue(stream.closed)

    def test_exact_bytes_and_http_failure(self):
        raw = b'PK\x00\xffsource bytes'
        with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, content=raw))) as c:
            self.assertEqual(fetch(c, 'https://www.ercot.com/test'), raw)
        with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(403))) as c:
            with self.assertRaises(httpx.HTTPStatusError):
                fetch(c, 'https://www.ercot.com/test')

if __name__ == '__main__':
    unittest.main()
