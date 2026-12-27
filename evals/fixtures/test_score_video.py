"""Run: python3 -m unittest discover -s evals/fixtures -p 'test_*.py' -v."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import score_video as v2

GOOD = """Oru conveyor. Motor full speed-la odudhu. Product keezha vizhudhu.

Operator check pannumbodhu speed reference fifty hertz. Drive reference-ai safe range-kulla kammi panna product sariyaa poagudhu.

Summary.
Drive reference speed-ai maaththum.

Ungalukku oru problem.

Oru fan romba vegamaa odudhu. Enna check pannuveenga? Comment-la sollunga.

Video useful-aa irundhaa like, share, subscribe pannunga.
"""
GOOD_JUDGE = dict(hook=9, pacing=8, clarity=8, material_errors=[],
                  coverage_ok=True, owner_story_ok=True, tts_ok=True,
                  visual_grounding_ok=True)
KEYWORD = "Alarm. Zero.\n\nSummary.\nZero.\n\nUngalukku oru problem.\nEnna?"
WRONG_PORT = ("Oru conveyor. Trip.\n\nModbus TCP port seven seven seven.\n\n"
              "Summary.\nPort seven seven seven.\n\nUngalukku oru problem.\nEnna?")
DELAYED = ("Oru conveyor. Product keezha vizhudhu. Enna kaaranam?\n\n"
           "Operator checks motor.\n\nVFD speed setting thappu.\n\n"
           "Summary.\nSpeed setting.\n\nUngalukku oru problem.\nEnna check pannuveenga?")
INNIKI = GOOD.replace("Oru conveyor.", "Oru conveyor. Inniki shift-la product varaadhu.")
AGENDA = GOOD.replace("Oru conveyor.", "Inniki Profinet eppadi vela seiyudhu-nu paakkalaam.")
SPOKEN = GOOD.replace("fifty hertz", "four seven hertz; M B A P")
RAW_TTS = GOOD.replace("fifty hertz", "47 Hz; MBAP")

class Tests(unittest.TestCase):
    def test_empty_script(self):
        with self.assertRaisesRegex(ValueError, "Empty script"):
            v2.rules(" \n ")
    def test_keyword_only_does_not_earn_proxy_points(self):
        j = dict(GOOD_JUDGE, hook=3, pacing=2, clarity=1, coverage_ok=False, owner_story_ok=False)
        r = v2.score_script("keyword", KEYWORD, j)
        self.assertEqual(r["words"], 8)
        self.assertFalse(r["eligible"])
        self.assertEqual(r["composite"], 2)
        self.assertNotIn("hook", v2.rules(KEYWORD))
    def test_false_port_gate_even_with_perfect_hook_and_pacing(self):
        j = dict(GOOD_JUDGE, hook=10, pacing=10, clarity=3,
                 material_errors=["777 is wrong for standard Modbus TCP; 502 per TCP-02"])
        r = v2.score_script("wrong-port", WRONG_PORT, j)
        self.assertEqual(r["composite"], 7.67)
        self.assertFalse(r["eligible"])
        self.assertTrue(any("material error" in b for b in r["blockers"]))
    def test_clarity_cap_is_enforced(self):
        with self.assertRaisesRegex(ValueError, "clarity must be <=3"):
            v2.score_script("bad", GOOD, dict(GOOD_JUDGE, material_errors=["wrong value"]))
    def test_delayed_loop_not_automatically_penalized(self):
        r = v2.score_script("delayed", DELAYED, GOOD_JUDGE)
        self.assertTrue(r["eligible"])
        self.assertEqual(r["pacing"], 8)
        self.assertGreaterEqual(r["qa"], 2)
    def test_ordinary_inniki_passes_agenda_lint(self):
        self.assertFalse(v2.rules(INNIKI)["lint_failures"])
    def test_real_agenda_and_reference_fail(self):
        for t in [AGENDA, GOOD.replace("Oru conveyor.", "Indha video-la paappom."),
                  GOOD.replace("Oru conveyor.", "Pona video-la paathom."),
                  GOOD.replace("Oru conveyor.", "Next video-la paappom.")]:
            with self.subTest(t=t[:48]):
                self.assertIn("agenda or episode reference", v2.rules(t)["lint_failures"])
    def test_tts_spelling_is_review_only(self):
        a, b = v2.score_script("raw", RAW_TTS, GOOD_JUDGE), v2.score_script("spoken", SPOKEN, GOOD_JUDGE)
        self.assertIn("47", a["tts_review"])
        self.assertIn("MBAP", a["tts_review"])
        self.assertNotIn("MBAP", b["tts_review"])
        self.assertEqual(a["composite"], b["composite"])
        self.assertTrue(a["eligible"] and b["eligible"])
    def test_markup_gate(self):
        for tag in ["<pause>", "[SFX]", "<camera>"]:
            with self.subTest(tag=tag):
                self.assertFalse(v2.score_script("markup", GOOD+tag, GOOD_JUDGE)["eligible"])
    def test_missing_duplicate_out_of_order_and_empty_markers(self):
        for t in [GOOD.replace("Ungalukku oru problem.", ""),
                  GOOD.replace("Summary.", "Summary.\nSummary."),
                  "Oru conveyor.\n\nUngalukku oru problem.\nEnna?\n\nSummary.\nRecap.",
                  "Summary.\nNothing.\nUngalukku oru problem.\nEnna?",
                  GOOD.replace("Drive reference speed-ai maaththum.", "")]:
            with self.subTest(t=t[:50]):
                self.assertFalse(v2.score_script("marker", t, GOOD_JUDGE)["eligible"])
    def test_all_judge_gates_individually(self):
        for flag in v2.FLAGS:
            with self.subTest(flag=flag):
                j = dict(GOOD_JUDGE, **{flag: False})
                r = v2.score_script("gate", GOOD, j)
                self.assertFalse(r["eligible"])
                self.assertIn(flag+"=false", r["blockers"])
    def test_invalid_judges_fail_closed(self):
        for j in [None, {}, dict(GOOD_JUDGE, hook=True), dict(GOOD_JUDGE, hook=11),
                  dict(GOOD_JUDGE, hook=8.0), dict(GOOD_JUDGE, owner_story_ok=1),
                  dict(GOOD_JUDGE, material_errors="wrong"), dict(GOOD_JUDGE, material_errors=[""]),
                  {k:v for k,v in GOOD_JUDGE.items() if k!="coverage_ok"}]:
            with self.subTest(j=j):
                with self.assertRaisesRegex(ValueError, "Invalid or missing"):
                    v2.score_script("bad", GOOD, j)
    def test_words_and_sentence_lengths_do_not_change_score(self):
        r1 = v2.score_script("short", GOOD, GOOD_JUDGE)
        r2 = v2.score_script("long", GOOD.replace("Summary.", " ".join(["Extra."]*500)+"\n\nSummary."), GOOD_JUDGE)
        self.assertGreater(r2["words"], 450)
        self.assertEqual(r1["composite"], r2["composite"])
    def test_train_default_never_reads_holdout_and_missing_judge_fails(self):
        with tempfile.TemporaryDirectory() as root:
            root = Path(root)
            (root/"train").mkdir()
            (root/"test").mkdir()
            (root/"train"/"ok.txt").write_text(GOOD)
            # Invalid UTF-8: reading test at all would fail. No judge for it.
            (root/"test"/"hidden.txt").write_bytes(b"\xff\xfe")
            jf=root/"judge.json"
            jf.write_text(json.dumps({"ok":GOOD_JUDGE}))
            result = v2.score_round(root, jf)
            self.assertEqual(set(result), {"train"})
            self.assertTrue(result["train"]["eligible"])
            with self.assertRaises(ValueError):
                v2.score_round(root, jf, "test")
            with self.assertRaisesRegex(ValueError, "Missing judge file"):
                v2.score_round(root, root/"no.json")
            jf.write_text("{}")
            with self.assertRaisesRegex(ValueError, "Invalid or missing"):
                v2.score_round(root, jf)
    def test_aggregate_selection_score_none_on_any_blocker(self):
        with tempfile.TemporaryDirectory() as root:
            root=Path(root)
            (root/"train").mkdir()
            for i in ("ok", "blocked"):
                (root/"train"/f"{i}.txt").write_text(GOOD)
            jf=root/"judge.json"
            jf.write_text(json.dumps({"ok":GOOD_JUDGE,
                                      "blocked":dict(GOOD_JUDGE, coverage_ok=False)}))
            r=v2.score_round(root,jf)["train"]
            self.assertFalse(r["eligible"])
            self.assertIsNone(r["selection_score"])
            self.assertEqual(len(r["rows"]),2)
            self.assertEqual(r["mean"],8.33)
    def test_existing_cli_and_invalid_judge_exit(self):
        with tempfile.TemporaryDirectory() as root:
            root=Path(root)
            (root/"train").mkdir()
            (root/"train"/"ok.txt").write_text(GOOD)
            judge=root/"j.json"
            judge.write_text(json.dumps({"ok":GOOD_JUDGE}))
            cli=[sys.executable,str(Path(v2.__file__)),str(root),"--judge",str(judge)]
            run=subprocess.run(cli,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            self.assertTrue(json.loads(run.stdout)["train"]["eligible"])
            judge.write_text("{}")
            run=subprocess.run(cli,capture_output=True,text=True)
            self.assertEqual(run.returncode,2)
            self.assertIn("Invalid or missing",run.stderr)

if __name__ == "__main__":
    unittest.main()
