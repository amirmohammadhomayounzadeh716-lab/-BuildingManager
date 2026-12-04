import tempfile
import unittest
from pathlib import Path

from building_manager.ai_agent import parse_agent_reply, ALLOWED_ACTIONS, execute_action
from building_manager.database import Database


class FakeApp:
    year = 1405
    month = 1

    def __init__(self, db):
        self.db = db
        self.render_count = 0

    def render(self):
        self.render_count += 1

    def reload_preferences(self):
        self.reload_count = getattr(self, "reload_count", 0) + 1


class AIAgentProtocolTests(unittest.TestCase):
    def test_parses_valid_action(self):
        result = parse_agent_reply(
            '{"type":"action","action":"create_expense","arguments":{"title":"آب","amount":120},"message":"ثبت هزینه"}'
        )
        self.assertEqual(result["action"], "create_expense")
        self.assertEqual(result["arguments"]["amount"], 120)

    def test_parses_final_answer(self):
        result = parse_agent_reply('{"type":"final","message":"تمام شد"}')
        self.assertEqual(result, {"type": "final", "message": "تمام شد"})

    def test_rejects_unlisted_action(self):
        with self.assertRaises(ValueError):
            parse_agent_reply('{"type":"action","action":"run_sql","arguments":{}}')

    def test_rejects_non_json(self):
        with self.assertRaises(ValueError):
            parse_agent_reply("do whatever you want")

    def test_parses_json_inside_markdown_fence(self):
        fence = chr(96) * 3
        raw = fence + "json" + chr(10) + '{"type":"final","message":"سلام"}' + chr(10) + fence
        self.assertEqual(parse_agent_reply(raw)["message"], "سلام")

    def test_extracts_json_surrounded_by_explanation(self):
        raw = "پاسخ ساختاریافته:" + chr(10) + '{"type":"action","action":"get_summary","arguments":{},"message":"گزارش"}' + chr(10) + "تمام"
        self.assertEqual(parse_agent_reply(raw)["action"], "get_summary")

    def test_handles_braces_inside_json_strings(self):
        raw = '{"type":"final","message":"متن دارای {آکولاد} است"}'
        self.assertIn("{آکولاد}", parse_agent_reply(raw)["message"])

    def test_allowlist_is_not_empty(self):
        self.assertIn("create_unit", ALLOWED_ACTIONS)
        self.assertIn("delete_payment", ALLOWED_ACTIONS)


class AIAgentDatabaseActionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Database(str(Path(self.temp.name) / "agent-test.sqlite3"))
        self.app = FakeApp(self.db)

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def test_create_and_update_unit_preserves_unchanged_fields(self):
        result = execute_action(self.app, "create_unit", {
            "number": "12", "floor": "3", "status": "owner",
            "owner": "مالک آزمایشی", "owner_phone": "09120000000",
            "notes": "یادداشت اول", "active": True
        })
        uid = result["unit_id"]
        updated = execute_action(self.app, "update_unit", {
            "unit_id": uid, "fields": {"notes": "یادداشت دوم"}
        })
        row = self.db.unit(uid)
        self.assertTrue(updated["saved"])
        self.assertEqual(row["owner"], "مالک آزمایشی")
        self.assertEqual(row["number"], "12")
        self.assertEqual(row["notes"], "یادداشت دوم")

    def test_create_financial_records_and_archive_unit(self):
        unit = execute_action(self.app, "create_unit", {
            "number": "21", "floor": "2", "status": "tenant",
            "owner": "مالک", "tenant": "مستأجر", "active": True
        })
        uid = unit["unit_id"]
        payment = execute_action(self.app, "create_payment", {
            "unit_id": uid, "kind": "charge", "amount": 1000,
            "paid_at": "1405/01/01", "notes": ""
        })
        expense = execute_action(self.app, "create_expense", {
            "title": "آب", "category": "قبوض", "amount": 2000,
            "paid_at": "1405/01/02", "account": 1, "notes": ""
        })
        income = execute_action(self.app, "create_income", {
            "title": "درآمد آزمایشی", "amount": 3000,
            "received_at": "1405/01/03", "source": "سایر",
            "category": "سایر", "account": 1, "notes": ""
        })
        self.assertTrue(payment["saved"])
        self.assertTrue(expense["saved"])
        self.assertTrue(income["saved"])
        result = execute_action(self.app, "delete_unit", {"unit_id": uid})
        self.assertEqual(result["result"], "archived")
        self.assertFalse(bool(self.db.unit(uid)["active"]))

    def test_rejects_invalid_action_arguments(self):
        with self.assertRaises(ValueError):
            execute_action(self.app, "create_expense", {
                "title": "", "amount": -1, "paid_at": "1405/01/01"
            })

    def test_debtors_and_unit_specific_assessment(self):
        unit = execute_action(self.app, "create_unit", {
            "number": "31", "floor": "1", "status": "owner",
            "owner": "مالک آزمایشی", "active": True
        })
        uid = unit["unit_id"]
        execute_action(self.app, "set_assessment", {
            "kind": "charge", "year": 1405, "month": 1, "amount": 1000
        })
        debtors = execute_action(self.app, "list_debtors", {
            "kind": "charge", "year": 1405, "month": 1
        })
        self.assertEqual(debtors["count"], 1)
        self.assertEqual(debtors["items"][0]["balance"], 1000)
        execute_action(self.app, "set_unit_assessment", {
            "unit_id": uid, "kind": "charge", "year": 1405,
            "month": 1, "amount": 500
        })
        debtors = execute_action(self.app, "list_debtors", {
            "kind": "charge", "year": 1405, "month": 1
        })
        self.assertEqual(debtors["items"][0]["balance"], 500)

    def test_settings_are_read_without_secrets_and_updated_through_allowlist(self):
        result = execute_action(self.app, "read_settings", {})
        self.assertNotIn("ai_api_key", result["settings"])
        updated = execute_action(self.app, "update_settings", {
            "fields": {"appearance": "dark", "font_size": "large",
                       "initial_export_balance": 25000}
        })
        self.assertTrue(updated["updated"])
        self.assertEqual(self.db.get("appearance"), "dark")
        self.assertEqual(self.db.get("font_size"), "large")
        self.assertEqual(self.db.get("initial_export_balance"), "25000")
        self.assertEqual(self.app.reload_count, 1)

    def test_category_and_income_source_management(self):
        execute_action(self.app, "add_category", {"name": "AI_AGENT_TEST_CAT_98231"})
        execute_action(self.app, "rename_category", {"old": "AI_AGENT_TEST_CAT_98231", "new": "AI_AGENT_TEST_CAT_RENAMED_98231"})
        self.assertIn("AI_AGENT_TEST_CAT_RENAMED_98231", self.db.categories())
        execute_action(self.app, "delete_category", {"name": "AI_AGENT_TEST_CAT_RENAMED_98231"})
        self.assertNotIn("AI_AGENT_TEST_CAT_RENAMED_98231", self.db.categories())

        execute_action(self.app, "add_income_source", {"name": "AI_AGENT_TEST_SOURCE_98231"})
        execute_action(self.app, "rename_income_source", {"old": "AI_AGENT_TEST_SOURCE_98231", "new": "AI_AGENT_TEST_SOURCE_RENAMED_98231"})
        self.assertIn("AI_AGENT_TEST_SOURCE_RENAMED_98231", self.db.income_sources())
        execute_action(self.app, "delete_income_source", {"name": "AI_AGENT_TEST_SOURCE_RENAMED_98231"})
        self.assertNotIn("AI_AGENT_TEST_SOURCE_RENAMED_98231", self.db.income_sources())


if __name__ == "__main__":
    unittest.main()
