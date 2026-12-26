import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class NavigationAccessibilityTests(unittest.TestCase):
    def test_search_input_has_an_accessible_name(self):
        match = re.search(r'<input\b[^>]*id="searchQuery"[^>]*>', HTML)
        self.assertIsNotNone(match)
        self.assertIn('aria-label="Search the eight learning sections"', match.group(0))

    def test_travel_toggle_controls_a_collapsed_menu(self):
        button = re.search(r'<button\b[^>]*id="travelToggle"[^>]*>', HTML)
        menu = re.search(r'<section\b[^>]*id="travelMega"[^>]*>', HTML)
        self.assertIsNotNone(button)
        self.assertIsNotNone(menu)
        self.assertIn('aria-expanded="false"', button.group(0))
        self.assertIn('aria-controls="travelMega"', button.group(0))
        self.assertIn('aria-hidden="true"', menu.group(0))

    def test_open_state_updates_visual_and_accessible_state_together(self):
        self.assertIn("menu.classList.toggle('open',open)", HTML)
        self.assertIn("menu.setAttribute('aria-hidden',String(!open))", HTML)
        self.assertIn("toggle.setAttribute('aria-expanded',String(open))", HTML)

    def test_escape_closes_menu_and_returns_focus_to_toggle(self):
        self.assertIn("document.addEventListener('keydown'", HTML)
        self.assertIn("if(e.key==='Escape')", HTML)
        self.assertIn("setMegaOpen(false)", HTML)
        self.assertIn("if(wasOpen)toggle.focus()", HTML)

    def test_skip_link_targets_main_learning_section(self):
        self.assertIn('<a class="skip-link" href="#thinking-room">Skip to Thinking Room</a>', HTML)
        self.assertIn('id="thinking-room"', HTML)
        self.assertIn(".skip-link:focus", HTML)

    def test_outside_click_closes_menu(self):
        self.assertIn("document.addEventListener('click'", HTML)
        self.assertIn("if(box&&!box.contains(e.target))setMegaOpen(false)", HTML)


if __name__ == "__main__":
    unittest.main()
