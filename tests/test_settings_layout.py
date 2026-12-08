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
        parent = 'memory_box = group(tabs[4], "حافظه بلندمدت قابل مدیریت")'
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


if __name__ == "__main__":
    unittest.main()
