import unittest
from unittest.mock import patch

from security.check_zap_report import analyze_zap_report, main

class TestAnalyzeZapReport(unittest.TestCase):
    def test_analyze_zap_report(self):
        # Test data
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {"riskcode": "3"},
                        {"riskcode": "2"},
                        {"riskcode": "1"}
                    ]
                }
            ]
        }

        # Expected result
        expected_counts = {
            'high': 1,
            'medium': 1,
            'low': 1,
            'informational': 0
        }

        # Call the function and assert the result
        actual_counts = analyze_zap_report(zap_report)
        self.assertEqual(actual_counts, expected_counts)

    def test_analyze_zap_report_empty(self):
        zap_report = {
            "site": [
                {
                    "alerts": []
                }
            ]
        }

        expected_counts = {
            'high': 0,
            'medium': 0,
            'low': 0,
            'informational': 0
        }

        actual_counts = analyze_zap_report(zap_report)
        self.assertEqual(actual_counts, expected_counts)

    def test_analyze_zap_report_invalid_format(self):
        zap_report = "invalid_format"

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

    def test_analyze_zap_report_empty_site(self):
        zap_report = {
            "site": []
        }

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

    def test_infomational_alerts(self):
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {"riskcode": "0"},
                        {"riskcode": "0"}
                    ]
                }
            ]
        }

        expected_counts = {
            'high': 0,
            'medium': 0,
            'low': 0,
            'informational': 2
        }

        actual_counts = analyze_zap_report(zap_report)
        self.assertEqual(actual_counts, expected_counts)

    def test_invalid_alerts_format(self):
        zap_report = {
            "site": [
                {
                    "alerts": "invalid_alerts_format"
                }
            ]
        }

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

    def test_invalid_site_format(self):
        zap_report = {
            "site": "invalid_site_format"
        }

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

    def test_missing_site_key(self):
        zap_report = {
            "not_site": []
        }

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

    def test_unknown_riskcode(self):
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {"riskcode": "4"}  # Unknown riskcode
                    ]
                }
            ]
        }

        with self.assertRaises(KeyError):
            analyze_zap_report(zap_report)

    def test_missing_riskcode_key(self):
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {}  # Missing riskcode key
                    ]
                }
            ]
        }

        with self.assertRaises(KeyError):
            analyze_zap_report(zap_report)

    def test_multiple_sites(self):
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {"riskcode": "3"},
                        {"riskcode": "2"}
                    ]
                },
                {
                    "alerts": [
                        {"riskcode": "1"},
                        {"riskcode": "0"}
                    ]
                }
            ]
        }

        expected_counts = {
            'high': 1,
            'medium': 1,
            'low': 1,
            'informational': 1
        }

        actual_counts = analyze_zap_report(zap_report)
        self.assertEqual(actual_counts, expected_counts)

    def test_invalid_individual_site_format(self):
        zap_report = {
            "site": [None]  # Invalid site format
        }

        with self.assertRaises(ValueError):
            analyze_zap_report(zap_report)

class TestMainFunction(unittest.TestCase):
    def test_main_function(self):
        # This test will check if the main function runs without exceptions
        # and returns the expected exit code.
        zap_report = {
            "site": [
                {
                    "alerts": [
                        {"riskcode": "0"}
                    ]
                }
            ]
        }

        with patch('security.check_zap_report.load_zap_report', return_value=zap_report):
            actual_exit_code = main()
            self.assertEqual(actual_exit_code, 0)  # Expecting exit code 0

if __name__ == '__main__':
    unittest.main()