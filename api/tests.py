from django.core.management import call_command
from rest_framework.test import APITestCase

from .models import Company, QueryLog


class TeamBoardTests(APITestCase):
    def setUp(self):
        call_command("seed_kb", verbosity=0)
        self.payload = {
            "username": "acmecorp",
            "password": "securepass123",
            "company_name": "Acme Corp",
            "email": "dev@acmecorp.com",
        }

    def register(self, **extra):
        return self.client.post("/api/auth/register/", {**self.payload, **extra}, format="json")

    def auth(self):
        token = self.register().data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def query(self, body):
        return self.client.post("/api/kb/query/", body, format="json")

    def test_register_ignores_role_and_rejects_duplicate(self):
        response = self.register(role="admin")
        self.assertEqual(response.status_code, 201)
        company = Company.objects.get()
        self.assertEqual(company.role, "client")
        self.assertEqual(company.api_key, response.data["api_key"])
        self.assertEqual(company.company_name, "Acme Corp")
        self.assertEqual(self.register().status_code, 400)

    def test_login(self):
        self.register()
        good = {"username": "acmecorp", "password": "securepass123"}
        self.assertEqual(self.client.post("/api/auth/login/", good).status_code, 200)
        bad = {**good, "password": "wrong"}
        self.assertEqual(self.client.post("/api/auth/login/", bad).status_code, 401)

    def test_query(self):
        self.assertEqual(self.query({"search": "jwt"}).status_code, 401)
        self.auth()
        self.assertGreater(self.query({"search": "SELECT_RELATED"}).data["count"], 1)
        self.assertEqual(self.query({"search": "zzzz"}).data["results"], [])
        self.assertEqual(self.query({}).status_code, 400)
        self.assertEqual(self.query({"search": "  "}).status_code, 400)
        self.assertEqual(QueryLog.objects.count(), 2)

    def test_usage_summary(self):
        self.auth()
        self.query({"search": "jwt"})
        url = "/api/admin/usage-summary/"
        self.assertEqual(self.client.get(url).status_code, 403)
        Company.objects.update(role="admin")
        data = self.client.get(url).data
        self.assertEqual((data["total_queries"], data["active_companies"]), (1, 1))
        self.assertEqual(data["top_search_terms"], [{"search_term": "jwt", "count": 1}])
