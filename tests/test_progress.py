"""Exercise the interview CLI against disposable private progress files."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "interview-bagu" / "scripts" / "progress.py"
CUSTOM = {
    "id": "local-question", "track": "java", "priority": "P0",
    "topic": "并发", "prompt": "请说明读写竞争。",
}


class ProgressCLI(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.state = Path(directory.name) / "progress.json"

    def cli(self, *args, payload=None, error=False):
        run = subprocess.run(
            [sys.executable, str(SCRIPT), "--state", str(self.state), *args],
            input=json.dumps(payload, ensure_ascii=False) if payload is not None else None,
            text=True, encoding="utf-8", capture_output=True,
            env={**os.environ, "PYTHONUTF8": "1"},
        )
        if error:
            self.assertNotEqual(run.returncode, 0, run.stdout)
            return json.loads(run.stderr)["error"]
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def state_on_disk(self):
        return json.loads(self.state.read_text(encoding="utf-8"))

    def init_custom(self):
        self.cli("init", "--questions", "-", payload=[CUSTOM])

    def test_private_question_with_followups_survives_restart_and_scores_once(self):
        self.init_custom()
        asked = self.cli("ask", "--expect-revision", "0")
        self.assertEqual(asked["current"]["question_id"], CUSTOM["id"])
        first = {"answer": "我会使用版本条件更新。", "prompt": "更新失败如何处理？"}
        second = {"answer": "读回当前版本。", "prompt": "如何限制重试次数？"}
        for revision, entry in [(1, first), (2, second)]:
            payload = {"question_id": CUSTOM["id"], **entry}
            self.cli("probe", "--expect-revision", str(revision), "--payload", "-", payload=payload)
            self.assertIn("Revision conflict", self.cli(
                "probe", "--expect-revision", str(revision), "--payload", "-", payload=payload, error=True,
            ))
        resumed = self.cli("status")
        self.assertEqual(resumed["current"]["probes"], [first, second])
        self.assertEqual(resumed["current"]["pending_prompt"], second["prompt"])
        self.assertEqual(resumed["current"]["prompt"], CUSTOM["prompt"])
        self.assertEqual(resumed["history_count"], 0)
        self.assertEqual(resumed["stats"][CUSTOM["id"]]["scored_attempts"], 0)
        self.assertFalse(resumed["current"]["hinted"])
        self.assertEqual(self.cli("ask", "--expect-revision", "3")["current"], resumed["current"])
        self.cli("hint", "--expect-revision", "3")
        score = {
            "attempt_id": "one-attempt", "question_id": CUSTOM["id"], "score": 9,
            "answer": "设置重试上限后转人工。", "feedback": "能解释竞争与重试边界。",
        }
        recorded = self.cli("record", "--expect-revision", "4", "--payload", "-", payload=score)
        self.assertIsNone(recorded["current"])
        self.assertEqual(recorded["stats"][CUSTOM["id"]]["scored_attempts"], 1)
        self.assertEqual(recorded["stats"][CUSTOM["id"]]["streak"], 0)
        retry = self.cli("record", "--expect-revision", "4", "--payload", "-", payload=score)
        self.assertFalse(retry["changed"])
        self.assertEqual(retry["revision"], recorded["revision"])
        self.assertEqual(retry["history_count"], 1)
        event, = self.state_on_disk()["history"]
        self.assertEqual(event["probes"], [first, second])
        self.assertEqual(event["answer"], score["answer"])
        self.assertFalse(event["independent"])
        self.assertIn("different content", self.cli(
            "record", "--expect-revision", "4", "--payload", "-", payload={**score, "score": 10}, error=True,
        ))

    def test_wrong_question_rejected_and_a_neutral_probe_counts_as_independent(self):
        self.init_custom()
        self.cli("ask", "--expect-revision", "0")
        turn = {"answer": "先检查版本。", "prompt": "版本何时变化？"}
        self.cli("probe", "--expect-revision", "1", "--payload", "-",
                 payload={"question_id": "another-id", **turn}, error=True)
        resumed = self.cli("status")
        self.assertEqual(resumed["revision"], 1)
        self.assertFalse(resumed["current"].get("probes"))
        self.cli("probe", "--expect-revision", "1", "--payload", "-", payload={"question_id": CUSTOM["id"], **turn})
        result = self.cli("record", "--expect-revision", "2", "--payload", "-", payload={
            "attempt_id": "independent", "question_id": CUSTOM["id"], "score": 9,
            "answer": "成功写入时递增版本。", "feedback": "覆盖了读写边界。",
        })
        self.assertEqual(result["stats"][CUSTOM["id"]]["streak"], 1)
        self.assertTrue(self.state_on_disk()["history"][0]["independent"])

    def test_skip_keeps_followup_history_without_grading(self):
        self.init_custom()
        self.cli("ask", "--expect-revision", "0")
        turn = {"answer": "还不确定。", "prompt": "怎样设计对照实验？"}
        self.cli("probe", "--expect-revision", "1", "--payload", "-", payload={"question_id": CUSTOM["id"], **turn})
        skip_args = ("skip", "--expect-revision", "2", "--question", CUSTOM["id"],
                     "--attempt-id", "one-skip", "--note", "稍后复练")
        skipped = self.cli(*skip_args)
        self.assertIsNone(skipped["current"])
        self.assertEqual(skipped["stats"][CUSTOM["id"]]["scored_attempts"], 0)
        self.assertFalse(self.cli(*skip_args)["changed"])
        event, = self.state_on_disk()["history"]
        self.assertEqual(event["probes"], [turn])
        self.assertEqual(event["note"], "稍后复练")
        self.assertIsNone(event["score"])

    def test_legacy_question_files_and_records_need_no_migration(self):
        self.init_custom()
        questions = self.state.parent / "more.json"
        new = {**CUSTOM, "id": "another-local", "track": "agent"}
        questions.write_text(json.dumps([new], ensure_ascii=False), encoding="utf-8-sig")
        self.cli("add", "--expect-revision", "0", "--questions", str(questions))
        self.cli("ask", "--expect-revision", "1", "--question", CUSTOM["id"])
        self.cli("record", "--expect-revision", "2", "--payload", "-", payload={
            "attempt_id": "legacy", "question_id": CUSTOM["id"], "score": 8,
            "answer": "独立作答", "feedback": "已达标",
        })
        self.cli("ask", "--expect-revision", "3", "--question", new["id"])
        legacy = self.state_on_disk()
        legacy["history"][0].pop("probes", None)
        legacy["current"].pop("probes", None)
        self.state.write_text(json.dumps(legacy, ensure_ascii=False), encoding="utf-8")
        resumed = self.cli("status")
        self.assertEqual(resumed["current"]["prompt"], new["prompt"])
        self.assertEqual(resumed["current"]["pending_prompt"], new["prompt"])
        self.assertEqual(resumed["stats"][CUSTOM["id"]]["streak"], 1)
        self.assertEqual(resumed["history_count"], 1)

    def test_default_init_and_card_read_without_saved_progress(self):
        initialized = self.cli("init")
        question = initialized["next"]
        questions = self.state_on_disk()["questions"]
        self.assertEqual({q["track"] for q in questions}, {"agent", "java"})
        self.assertTrue(all(set(q) == set(CUSTOM) for q in questions))
        self.state = self.state.with_name("does-not-exist.json")
        card = self.cli("card", question["id"])
        self.assertFalse(self.state.exists())
        self.assertEqual(card["prompt"], question["prompt"])
        self.assertTrue(card["probes"])
        self.assertTrue(card["anchors"])
        self.assertTrue(card["sources"])
        self.assertIn("no bundled card", self.cli("card", "only-a-private-id", error=True))

    def test_default_add_preserves_current_custom_question_and_is_repeatable(self):
        self.init_custom()
        asked = self.cli("ask", "--expect-revision", "0")
        merged = self.cli("add", "--expect-revision", "1")
        self.assertTrue(merged["changed"])
        self.assertEqual(merged["current"], asked["current"])
        questions = self.state_on_disk()["questions"]
        self.assertIn(CUSTOM, questions)
        self.assertGreater(len(questions), 1)
        retry = self.cli("add", "--expect-revision", str(merged["revision"]))
        self.assertFalse(retry["changed"])
        self.assertEqual(retry["revision"], merged["revision"])
        self.assertEqual(self.state_on_disk()["questions"], questions)


if __name__ == "__main__":
    unittest.main()
