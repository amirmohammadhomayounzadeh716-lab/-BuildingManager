import unittest
from pathlib import Path


class SettingsLayoutRegressionTests(unittest.TestCase):
    def test_memory_widget_is_created_after_its_parent(self):
        source_path = (
            Path(__file__).resolve().parents[1]
            / "building_manager"
            / "app.py"
        )
        source = source_path.read_text(encoding="utf-8")
        parent = 'memory_box = group(tab_content[4], "حافظه بلندمدت قابل مدیریت")'
        child = 'ai_memory_text = tk.Text(memory_box, height=5, wrap="word")'
        self.assertIn(parent, source)
        self.assertIn(child, source)
        self.assertLess(source.index(parent), source.index(child))

    def test_memory_widgets_use_grid_in_their_shared_parent(self):
        source_path = (
            Path(__file__).resolve().parents[1]
            / "building_manager"
            / "app.py"
        )
        source = source_path.read_text(encoding="utf-8")
        self.assertIn(
            'ai_memory_text.grid(row=2, column=0, columnspan=2',
            source,
        )

    def test_all_settings_tabs_have_scrollable_content(self):
        source_path = (
            Path(__file__).resolve().parents[1]
            / "building_manager"
            / "app.py"
        )
        source = source_path.read_text(encoding="utf-8")
        self.assertIn("def make_scrollable_tab(tab):", source)
        self.assertIn("index: make_scrollable_tab(tabs[index])", source)
        self.assertIn("for index in (0, 1, 4)", source)
        self.assertIn("group(tab_content[0],", source)
        self.assertIn("group(tab_content[1],", source)
        self.assertIn("group(tab_content[4],", source)
        self.assertIn("logical_canvas.configure(yscrollcommand=_autohide_scrollbar(logical_scroll))", source)
        self.assertIn("export_canvas.configure(yscrollcommand=_autohide_scrollbar(export_scroll))", source)
        self.assertIn("shortcut_canvas.configure(yscrollcommand=_autohide_scrollbar(shortcut_scroll))", source)

    def test_settings_save_button_is_pinned_to_visible_footer(self):
        source_path = (
            Path(__file__).resolve().parents[1]
            / "building_manager"
            / "app.py"
        )
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('save_bar.pack(side="bottom", fill="x"', source)
        self.assertIn(').grid(row=0, column=0, sticky="ew")', source)


if __name__ == "__main__":
    unittest.main()

class AIChatKeyboardRegressionTests(unittest.TestCase):
    def test_enter_sends_and_shift_enter_inserts_newline(self):
        source_path = Path(__file__).resolve().parents[1] / "building_manager" / "ai_agent_chat.py"
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('self.prompt.bind("<Return>", self._send_shortcut)', source)
        self.assertIn('self.prompt.bind("<Shift-Return>", self._insert_newline)', source)
        self.assertIn('def _insert_newline(self, _event=None):', source)

    def test_ai_chat_has_no_voice_controls_or_handlers(self):
        source_path = Path(__file__).resolve().parents[1] / "building_manager" / "ai_agent_chat.py"
        source = source_path.read_text(encoding="utf-8")
        self.assertNotIn("record_and_transcribe", source)
        self.assertNotIn("speak_last_answer", source)
        self.assertNotIn("ai_voice", source)

    def test_voice_feature_is_removed_from_repository(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse((root / "building_manager" / "ai_voice.py").exists())
        self.assertFalse((root / "tests" / "test_ai_voice.py").exists())
