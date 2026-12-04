import unittest

from building_manager.i18n import i18n, _validate_raw_i18n, messagebox


class ClipboardAndI18nTests(unittest.TestCase):
    def test_translation_table_is_valid(self):
        _validate_raw_i18n()

    def test_settings_and_clipboard_labels_translate(self):
        original_language = i18n.lang
        try:
            i18n.set_language("en")
            self.assertEqual(i18n.t("نام ساختمان"), "Building name")
            self.assertEqual(i18n.t("تنظیمات PDF و Excel"), "PDF and Excel settings")
            self.assertEqual(i18n.t("برش"), "Cut")
            self.assertEqual(i18n.t("کپی"), "Copy")
            self.assertEqual(i18n.t("پیست"), "Paste")
        finally:
            i18n.set_language(original_language)

    def test_messagebox_functions_use_translation_wrapper(self):
        for name in ("showinfo", "showwarning", "showerror", "askyesno"):
            function = getattr(messagebox, name)
            self.assertTrue(getattr(function, "_building_manager_i18n", False))


if __name__ == "__main__":
    unittest.main()
