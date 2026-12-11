from django.test import TestCase
from .models import Idea


class IdeaStatusFilterTests(TestCase):
    def setUp(self):
        self.planned_idea = Idea.objects.create(
            title="Planned idea",
            status=Idea.Status.PLANNED,
        )
        self.open_idea = Idea.objects.create(
            title="Open idea",
            status=Idea.Status.OPEN,
        )

    def test_status_query_filters_ideas_and_selects_tab(self):
        response = self.client.get("/", {"status": "planned"})

        self.assertEqual(list(response.context["ideas"]), [self.planned_idea])
        self.assertEqual(response.context["selected_status"], "planned")
        self.assertContains(response, 'href="?status=planned"')
        self.assertContains(response, 'href="?status=planned" class="rb-status-filter" aria-current="page">Planned</a>')

    def test_all_status_shows_every_idea(self):
        response = self.client.get("/", {"status": "all"})

        self.assertEqual(
            set(response.context["ideas"]),
            {self.planned_idea, self.open_idea},
        )
        self.assertEqual(response.context["selected_status"], "all")

    def test_invalid_status_defaults_to_all(self):
        response = self.client.get("/", {"status": "unknown"})

        self.assertEqual(
            set(response.context["ideas"]),
            {self.planned_idea, self.open_idea},
        )
        self.assertEqual(response.context["selected_status"], "all")


class IdeaDetailTests(TestCase):
    def setUp(self):
        self.idea = Idea.objects.create(
            title="Dynamic idea title",
            description="A description from the database.",
            status=Idea.Status.PLANNED,
            votes=2,
        )

    def test_detail_page_uses_idea_data_and_status_progress(self):
        response = self.client.get(f"/ideas/{self.idea.pk}/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.idea.title)
        self.assertContains(response, self.idea.description)
        self.assertContains(response, "2")
        self.assertEqual(
            [step["active"] for step in response.context["progress_steps"]],
            [True, True, False, False],
        )
        self.assertEqual(
            [step["current"] for step in response.context["progress_steps"]],
            [False, True, False, False],
        )

    def test_voting_increments_count_and_redirects(self):
        response = self.client.post(f"/ideas/{self.idea.pk}/")

        self.idea.refresh_from_db()
        self.assertEqual(self.idea.votes, 3)
        self.assertRedirects(response, f"/ideas/{self.idea.pk}/")

    def test_unknown_idea_returns_not_found(self):
        response = self.client.get("/ideas/9999/")

        self.assertEqual(response.status_code, 404)
