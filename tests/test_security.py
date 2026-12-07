
"""
AI Career Opportunity Agent
An Obtainable AI™ Product Initiative

Product Owner: Rena Cummings
Component: Automated Security Regression Testing
Version: 1.0

Security Objectives:
- Bandit B310 regression prevention
- HTTPS enforcement
- Approved endpoint validation
- Unauthorized redirect prevention
- Secure API response handling
- Connection cleanup
"""

import json
import unittest

from unittest.mock import patch

from agents.job_discovery import JobDiscoveryAgent


class TestJobDiscoverySecurity(unittest.TestCase):

    def setUp(self):

        self.agent = JobDiscoveryAgent()

    # ======================================
    # SECURITY TEST 01
    # APPROVED HTTPS ENDPOINT
    # ======================================

    def test_approved_https_endpoint(self):

        result = self.agent.validate_api_url(
            "https://remotive.com/api/remote-jobs"
        )

        self.assertEqual(result.scheme, "https")
        self.assertEqual(result.hostname, "remotive.com")

    # ======================================
    # SECURITY TEST 02
    # REJECT INSECURE HTTP
    # ======================================

    def test_reject_insecure_http(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "http://remotive.com/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 03
    # REJECT UNAUTHORIZED DOMAIN
    # ======================================

    def test_reject_unauthorized_domain(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://example.com/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 04
    # PREVENT LOCAL FILE ACCESS
    # ======================================

    def test_reject_local_file_access(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "file:///tmp/test.txt"
            )

    # ======================================
    # SECURITY TEST 05
    # REJECT CUSTOM URL SCHEMES
    # ======================================

    def test_reject_custom_scheme(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "ftp://remotive.com/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 06
    # REJECT UNAUTHORIZED API PATH
    # ======================================

    def test_reject_invalid_api_path(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://remotive.com/unauthorized"
            )

    # ======================================
    # SECURITY TEST 07
    # REJECT UNAUTHORIZED QUERY PARAMETERS
    # ======================================

    def test_reject_query_parameters(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://remotive.com/api/remote-jobs"
                "?redirect=example.com"
            )

    # ======================================
    # SECURITY TEST 08
    # REJECT URL FRAGMENTS
    # ======================================

    def test_reject_url_fragments(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://remotive.com/api/remote-jobs"
                "#unauthorized"
            )

    # ======================================
    # SECURITY TEST 09
    # REJECT DECEPTIVE DOMAIN
    # ======================================

    def test_reject_deceptive_domain(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://remotive.com.example.com"
                "/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 10
    # REJECT EMBEDDED CREDENTIALS
    # ======================================

    def test_reject_embedded_credentials(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://user@remotive.com"
                "/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 11
    # REJECT UNAPPROVED PORT
    # ======================================

    def test_reject_unapproved_port(self):

        with self.assertRaises(ValueError):

            self.agent.validate_api_url(
                "https://remotive.com:8080"
                "/api/remote-jobs"
            )

    # ======================================
    # SECURITY TEST 12
    # INVALID URL MUST NOT CONNECT
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_invalid_url_prevents_connection(
        self, mock_connection
    ):

        self.agent.api_url = (
            "https://example.com/api/remote-jobs"
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        mock_connection.assert_not_called()

    # ======================================
    # SECURITY TEST 13
    # PREVENT UNAUTHORIZED REDIRECTS
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_reject_redirect(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 302

        response.getheader.return_value = (
            "https://example.com"
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.request.assert_called_once()
        mock_connection.assert_called_once()
        response.read.assert_not_called()
        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 14
    # REJECT OVERSIZED API RESPONSE
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_reject_oversized_response(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 200

        max_size = 20 * 1024 * 1024

        response.read.return_value = (
            b"x" * (max_size + 1)
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        response.read.assert_called_once_with(
            max_size + 1
        )

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 15
    # REJECT MALFORMED JSON
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_reject_malformed_json(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 200

        response.read.return_value = (
            b"Invalid JSON Response"
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 16
    # REJECT INVALID JSON STRUCTURE
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_reject_invalid_json_structure(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 200

        response.read.return_value = (
            b'["invalid", "response"]'
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 17
    # REJECT INVALID JOB DATA
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_reject_invalid_job_data(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 200

        response.read.return_value = (
            b'{"jobs": "invalid"}'
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 18
    # HANDLE NETWORK TIMEOUT SECURELY
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_network_timeout(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        connection.request.side_effect = TimeoutError(
            "Connection timed out"
        )

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 19
    # VALID API RESPONSE
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_valid_api_response(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 200

        sample_jobs = [
            {
                "id": 1001,
                "title": "AI Product Manager",
                "company_name": "Test Company"
            }
        ]

        response.read.return_value = json.dumps(
            {"jobs": sample_jobs}
        ).encode("utf-8")

        result = self.agent.fetch_jobs()

        self.assertEqual(result, sample_jobs)

        mock_connection.assert_called_once_with(
            "remotive.com",
            timeout=30
        )

        connection.request.assert_called_once_with(
            "GET",
            "/api/remote-jobs",
            headers={
                "User-Agent":
                    "AI-Career-Opportunity-Agent/1.1",
                "Accept": "application/json"
            }
        )

        connection.close.assert_called_once()

    # ======================================
    # SECURITY TEST 20
    # SECURE CONNECTION CLEANUP
    # ======================================

    @patch("agents.job_discovery.http.client.HTTPSConnection")
    def test_secure_connection_cleanup(
        self, mock_connection
    ):

        connection = mock_connection.return_value

        response = connection.getresponse.return_value

        response.status = 500

        with self.assertRaises(RuntimeError):

            self.agent.fetch_jobs()

        connection.close.assert_called_once()


# ==========================================
# EXECUTE AUTOMATED SECURITY TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main(verbosity=2)
