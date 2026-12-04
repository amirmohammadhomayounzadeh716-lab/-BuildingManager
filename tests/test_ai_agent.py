import unittest

from building_manager.ai_agent import parse_agent_reply, ALLOWED_ACTIONS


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

    def test_allowlist_is_not_empty(self):
        self.assertIn("create_unit", ALLOWED_ACTIONS)
        self.assertIn("delete_payment", ALLOWED_ACTIONS)


if __name__ == "__main__":
    unittest.main()
