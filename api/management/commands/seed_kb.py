from django.core.management.base import BaseCommand

from api.models import KBEntry

ENTRIES = [
    ("database", "What is select_related in Django ORM?", "select_related performs a SQL JOIN and fetches related ForeignKey or OneToOne objects in one query."),
    ("database", "What is prefetch_related?", "prefetch_related runs a separate query per relation and joins in Python. Use it for many-to-many or reverse relations, where select_related cannot be used."),
    ("database", "How does transaction.atomic() work?", "It wraps database operations in a transaction: all are committed together, or all are rolled back if an exception is raised."),
    ("database", "When should I use Q objects?", "Use Q objects to build OR, AND and NOT conditions in Django ORM filters."),
    ("database", "What is a database index?", "An index is a data structure that speeds up reads at the cost of extra storage and slower writes."),
    ("api", "What is a JWT token?", "A JSON Web Token is a signed token carrying claims, commonly used for API authentication."),
    ("api", "What is the difference between 401 and 403?", "401 means authentication is missing or invalid. 403 means you are authenticated but not allowed."),
    ("api", "What is a REST API?", "An API that exposes resources over HTTP using standard methods such as GET, POST, PUT and DELETE."),
    ("framework", "What are Django signals?", "Signals let code react to events, for example post_save runs after a model is saved."),
    ("framework", "What is a serializer in Django REST framework?", "A serializer validates input and converts model instances to and from JSON for an API."),
    ("cloud", "What is Docker?", "Docker packages an application and its dependencies into containers that run the same everywhere, including in the cloud."),
    ("general", "Why use environment variables?", "They keep secrets such as database passwords and API keys out of source code."),
]


class Command(BaseCommand):
    help = "Seed the knowledge base (safe to run more than once)."

    def handle(self, *args, **options):
        added = 0
        for category, question, answer in ENTRIES:
            _, created = KBEntry.objects.get_or_create(
                question=question, defaults={"answer": answer, "category": category}
            )
            added += created
        self.stdout.write(self.style.SUCCESS(f"Added {added} KB entries."))
