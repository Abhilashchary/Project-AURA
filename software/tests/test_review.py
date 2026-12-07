import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from aura.server import Handler, TOKEN


class DockApiTests(unittest.TestCase):
    def test_fractional_sensor_values_and_invalid_types(self):
        with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            try:
                for temperature, expected in [(25.5, 200), (True, 400)]:
                    conn = HTTPConnection(*server.server_address)
                    sample = dict(requested=True, marker_age=.125,
                                  marker_confidence=.95, temperature_c=temperature)
                    conn.request('POST', '/dock', json.dumps(dict(sample=sample)),
                                 {'Host': 'localhost:8765', 'Origin': 'http://localhost:8765',
                                  'X-Aura-Token': TOKEN})
                    response = conn.getresponse()
                    self.assertEqual(response.status, expected)
                    if expected == 200:
                        self.assertEqual(json.load(response)['mode'], 'ALIGN_SIM')
                    conn.close()
            finally:
                server.shutdown()
                worker.join()


class NavigationTrialTests(unittest.TestCase):
    def test_nominal_standoff_and_withdrawal(self):
        from aura.navigation_trial import trial
        history = trial()
        self.assertGreater(history[-1][4], 2)
        self.assertLess(history[-1][4], 2.11)
        stopped = trial(revoke_at=10)
        self.assertEqual(stopped[10][1:3], stopped[-1][1:3])
        self.assertEqual(stopped[-1][3], 'HOLD')
