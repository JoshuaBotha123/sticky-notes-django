from django.test import TestCase
from django.urls import reverse

from .forms import NoteForm
from .models import Note


class NoteModelTest(TestCase):
    """Tests for the Note model."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note", content="This is a test note."
        )

    def test_note_has_title(self):
        self.assertEqual(self.note.title, "Test Note")

    def test_note_has_content(self):
        self.assertEqual(self.note.content, "This is a test note.")

    def test_note_has_created_at(self):
        self.assertIsNotNone(self.note.created_at)

    def test_str_returns_title(self):
        self.assertEqual(str(self.note), "Test Note")


class NoteFormTest(TestCase):
    """Tests for the NoteForm."""

    def test_form_is_valid_with_title_and_content(self):
        form = NoteForm(data={"title": "Hello", "content": "World"})
        self.assertTrue(form.is_valid())

    def test_form_is_invalid_without_title(self):
        form = NoteForm(data={"title": "", "content": "World"})
        self.assertFalse(form.is_valid())

    def test_form_is_invalid_without_content(self):
        form = NoteForm(data={"title": "Hello", "content": ""})
        self.assertFalse(form.is_valid())


class NoteViewTest(TestCase):
    """Tests for the views (Create, Read, Update, Delete)."""

    def setUp(self):
        self.note = Note.objects.create(
            title="Test Note", content="This is a test note."
        )

    # Read
    def test_note_list_view(self):
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertTemplateUsed(response, "notes/note_list.html")

    def test_note_list_view_when_empty(self):
        Note.objects.all().delete()
        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "No notes yet")

    def test_note_detail_view(self):
        response = self.client.get(
            reverse("note_detail", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    def test_note_detail_view_missing_note_returns_404(self):
        response = self.client.get(reverse("note_detail", args=[999]))
        self.assertEqual(response.status_code, 404)

    # Create
    def test_note_create_page_loads(self):
        response = self.client.get(reverse("note_create"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_note_create_saves_note(self):
        response = self.client.post(
            reverse("note_create"),
            {"title": "New Note", "content": "New content"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    def test_note_create_with_empty_title_does_not_save(self):
        response = self.client.post(
            reverse("note_create"), {"title": "", "content": "No title"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)

    # Update
    def test_note_update_page_loads(self):
        response = self.client.get(
            reverse("note_update", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_update_changes_note(self):
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {"title": "Updated", "content": "Updated content"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated")
        self.assertEqual(self.note.content, "Updated content")

    # Delete
    def test_note_delete_confirm_page_loads(self):
        response = self.client.get(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Are you sure")

    def test_note_delete_removes_note(self):
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())
