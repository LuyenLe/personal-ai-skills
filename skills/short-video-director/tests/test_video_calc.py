import copy, json, os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "video_calc.py")
EX = os.path.join(HERE, "..", "examples")
SHOTS = json.load(open(os.path.join(EX, "pilot_shots.json")))
BIBLE = json.load(open(os.path.join(EX, "pilot_bible.json")))


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def jf(obj, suffix=".json"):
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False))
    return path


def shots():
    return copy.deepcopy(SHOTS)


class TestValidate(unittest.TestCase):
    def test_pilot_clean(self):
        rc, out = run("validate", jf(shots()))
        self.assertEqual(rc, 0); self.assertIn("TOTAL_DURATION_S 20 (shots: 5)", out)
        self.assertIn("TIME S03 8s-13s", out); self.assertNotIn("E_", out)

    def test_missing_field(self):
        d = shots(); del d["shots"][1]["lighting"]
        rc, out = run("validate", jf(d))
        self.assertEqual(rc, 1); self.assertIn("E_MISSING_FIELD S02.lighting", out)

    def test_missing_props_key(self):
        d = shots(); del d["shots"][2]["props"]
        rc, out = run("validate", jf(d)); self.assertIn("E_MISSING_FIELD S03.props", out)

    def test_empty_props_ok(self):
        d = shots(); d["shots"][2]["props"] = []
        rc, out = run("validate", jf(d)); self.assertNotIn("E_MISSING_FIELD S03.props", out)

    def test_duplicate_id(self):
        d = shots(); d["shots"][1]["id"] = "S01"
        rc, out = run("validate", jf(d)); self.assertIn("E_DUPLICATE_ID S01", out)

    def test_bad_duration(self):
        for bad in (0, -2, "3", None, True):
            d = shots(); d["shots"][0]["duration_s"] = bad
            rc, out = run("validate", jf(d))
            self.assertIn("E_BAD_DURATION S01", out, bad)

    def test_target_mismatch(self):
        d = shots(); d["meta"]["target_duration_s"] = 18
        rc, out = run("validate", jf(d))
        self.assertEqual(rc, 1); self.assertIn("E_TARGET_MISMATCH total 20 vs target 18 (difference 2", out)

    def test_target_tolerance(self):
        d = shots(); d["meta"]["target_duration_s"] = 19.5
        rc, out = run("validate", jf(d), "--tol", "0.5")
        self.assertEqual(rc, 0); self.assertIn("OK target_duration_s", out)

    def test_over_max(self):
        d = shots(); d["meta"]["max_duration_s"] = 15
        rc, out = run("validate", jf(d)); self.assertIn("E_OVER_MAX_DURATION total 20 > max 15", out)

    def test_max_unknown_not_invented(self):
        rc, out = run("validate", jf(shots()))
        self.assertIn("UNKNOWN meta.max_duration_s", out); self.assertNotIn("E_OVER_MAX", out)

    def test_speech_too_fast(self):
        d = shots(); d["shots"][0]["audio"]["voiceover"] = "one two three four five six seven eight nine ten eleven twelve"
        rc, out = run("validate", jf(d)); self.assertIn("E_SPEECH_TOO_FAST S01 12 words / 3s = 4.00", out)

    def test_speech_no_limit_note(self):
        d = shots(); del d["meta"]["max_wps"]
        rc, out = run("validate", jf(d)); self.assertIn("NOTE meta.max_wps not supplied", out)

    def test_vietnamese_speech_words(self):
        d = shots(); d["shots"][0]["audio"]["voiceover"] = "Bữa trưa chỉ với ba bước"
        rc, out = run("validate", jf(d)); self.assertIn("S01 6 words / 3s = 2.00", out)

    def test_cta_missing_shot(self):
        d = shots(); d["meta"]["cta_shot"] = "S99"
        rc, out = run("validate", jf(d)); self.assertIn("E_CTA_SHOT_NOT_FOUND S99", out)

    def test_cta_position(self):
        rc, out = run("validate", jf(shots())); self.assertIn("CTA S05 starts at 17s of 20s total", out)

    def test_state_word_flagged(self):
        d = shots(); d["shots"][0]["characters"][0]["action"] = "feels nostalgic about home cooking"
        rc, out = run("validate", jf(d)); self.assertIn("W_STATE_WORD S01 MAI", out)

    def test_static_action_flagged(self):
        d = shots(); d["shots"][0]["characters"][0]["action"] = "stands there"
        rc, out = run("validate", jf(d)); self.assertIn("W_STATIC_ACTION S01 MAI", out)
        d["shots"][0]["characters"][0]["action"] = "looks at camera"
        rc, out = run("validate", jf(d)); self.assertIn("W_STATIC_ACTION", out)

    def test_thin_action(self):
        d = shots(); d["shots"][0]["characters"][0]["action"] = "cooks"
        rc, out = run("validate", jf(d)); self.assertIn("W_THIN_ACTION S01", out)

    def test_observable_action_not_flagged(self):
        rc, out = run("validate", jf(shots()))
        self.assertNotIn("W_", out)

    def test_no_shots_and_bad_file(self):
        rc, out = run("validate", jf({"shots": []})); self.assertEqual(rc, 1); self.assertIn("E_NO_SHOTS", out)
        rc, out = run("validate", jf("not json")); self.assertEqual(rc, 2); self.assertIn("E_INPUT", out)
        rc, out = run("validate", "/nonexistent.json"); self.assertEqual(rc, 2)


class TestContinuity(unittest.TestCase):
    def test_pilot_clean(self):
        rc, out = run("continuity", jf(shots()), jf(BIBLE))
        self.assertEqual(rc, 0); self.assertNotIn("W_", out)

    def test_clothing_change_error(self):
        d = shots(); d["shots"][2]["characters"][0]["clothing"] = "blue shirt"
        rc, out = run("continuity", jf(d), jf(BIBLE))
        self.assertEqual(rc, 1); self.assertIn("E_CONT_CLOTHING S02->S03 MAI", out)
        self.assertIn("W_BIBLE_CLOTHING S03 MAI", out)

    def test_clothing_change_declared(self):
        d = shots(); c = d["shots"][2]; c["characters"][0]["clothing"] = "blue shirt"; c["changes"] = ["props", "clothing"]
        d["shots"][3]["changes"] = ["position", "props", "clothing"]
        rc, out = run("continuity", jf(d), jf(BIBLE))
        self.assertEqual(rc, 0); self.assertNotIn("E_CONT_CLOTHING", out); self.assertNotIn("W_BIBLE_CLOTHING S03", out)

    def test_unknown_character(self):
        d = shots(); d["shots"][0]["characters"][0]["id"] = "BAO"
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertEqual(rc, 1); self.assertIn("E_BIBLE_CHAR S01", out)

    def test_axis_flip(self):
        d = shots(); d["shots"][2]["characters"][0]["facing"] = "left"
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("W_CONT_AXIS S02->S03 MAI facing right -> left", out)
        d["shots"][2]["changes"] = ["props", "axis"]
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertNotIn("W_CONT_AXIS", out)

    def test_side_jump(self):
        d = shots(); d["shots"][2]["characters"][0]["side"] = "right"
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("W_CONT_POSITION S02->S03", out)

    def test_prop_vanishes(self):
        d = shots(); d["shots"][2]["changes"] = []
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("W_CONT_PROPS S02->S03", out)

    def test_prop_never_introduced(self):
        d = shots(); d["shots"][1]["characters"][0]["holding"] = ["measuring cup", "umbrella"]
        d["shots"][1]["changes"] = ["position"]
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("W_PROP_ORIGIN S02 MAI holds 'umbrella'", out)

    def test_lighting_and_time(self):
        d = shots(); d["shots"][3]["lighting"] = "harsh midday sun"; d["shots"][3]["time_of_day"] = "evening"
        rc, out = run("continuity", jf(d), jf(BIBLE))
        self.assertIn("W_CONT_LIGHTING S03->S04", out); self.assertIn("W_CONT_TIME S03->S04", out)

    def test_location_jump_in_scene(self):
        d = shots(); d["shots"][3]["location"] = "balcony"
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("W_CONT_LOCATION S03->S04", out)

    def test_new_scene_resets(self):
        d = shots(); d["shots"][3]["scene"] = "2"; d["shots"][3]["location"] = "balcony"
        d["shots"][3]["characters"][0]["clothing"] = "red coat"
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertNotIn("E_CONT_CLOTHING S03->S04", out)
        self.assertIn("W_BIBLE_CLOTHING S04", out)

    def test_missing_optional_fields_noted(self):
        d = shots()
        for s in d["shots"]:
            for c in s["characters"]:
                c.pop("facing", None); c.pop("side", None)
        rc, out = run("continuity", jf(d), jf(BIBLE)); self.assertIn("NOTE", out); self.assertIn("were skipped", out)


class TestPrompts(unittest.TestCase):
    def test_descriptor_verbatim_every_shot(self):
        rc, out = run("prompts", jf(shots()), jf(BIBLE))
        desc = BIBLE["characters"][0]["descriptor"]
        self.assertEqual(rc, 0); self.assertEqual(out.count(desc), 5)
        self.assertEqual(out.count("NEGATIVE: extra fingers"), 5); self.assertIn("aspect ratio 9:16", out)

    def test_motion_has_action_and_camera(self):
        rc, out = run("prompts", jf(shots()), jf(BIBLE))
        self.assertIn("S03 MOTION: MAI: presses the cook button with her index finger", out)
        self.assertIn("camera movement: static; duration 5s", out)

    def test_missing_descriptor_error(self):
        b = copy.deepcopy(BIBLE); b["characters"][0]["descriptor"] = ""
        rc, out = run("prompts", jf(shots()), jf(b)); self.assertEqual(rc, 1); self.assertIn("E_NO_DESCRIPTOR S01", out)

    def test_no_aspect_unknown(self):
        d = shots(); del d["meta"]["aspect"]
        rc, out = run("prompts", jf(d), jf(BIBLE)); self.assertIn("UNKNOWN meta.aspect", out); self.assertNotIn("aspect ratio", out)

    def test_no_negative_unknown(self):
        b = copy.deepcopy(BIBLE); del b["negative"]
        rc, out = run("prompts", jf(shots()), jf(b)); self.assertIn("NEGATIVE: UNKNOWN", out)


def clips(**over):
    out = [{"shot_id": s["id"], "file": s["id"] + ".mp4", "duration_s": s["duration_s"], "width": 1080, "height": 1920,
            "has_audio": True} for s in SHOTS["shots"]]
    return {"clips": out}


class TestReconcile(unittest.TestCase):
    def test_clean(self):
        rc, out = run("reconcile", jf(shots()), jf(clips()), "--tol", "0.2")
        self.assertEqual(rc, 0); self.assertIn("DONE reconcile: 5 planned, 5 clips, 0 errors", out)

    def test_missing(self):
        c = clips(); del c["clips"][2]
        rc, out = run("reconcile", jf(shots()), jf(c)); self.assertEqual(rc, 1); self.assertIn("E_MISSING_SHOT S03", out)

    def test_repeated(self):
        c = clips(); c["clips"].append(dict(c["clips"][1]))
        rc, out = run("reconcile", jf(shots()), jf(c)); self.assertIn("E_REPEATED_SHOT S02 appears 2 times", out)

    def test_unknown_shot(self):
        c = clips(); c["clips"][0]["shot_id"] = "S77"
        rc, out = run("reconcile", jf(shots()), jf(c)); self.assertIn("E_UNKNOWN_SHOT S77", out); self.assertIn("E_MISSING_SHOT S01", out)

    def test_order(self):
        c = clips(); c["clips"][0], c["clips"][1] = c["clips"][1], c["clips"][0]
        rc, out = run("reconcile", jf(shots()), jf(c)); self.assertIn("E_ORDER", out)

    def test_duration_tolerance(self):
        c = clips(); c["clips"][1]["duration_s"] = 6.5
        rc, out = run("reconcile", jf(shots()), jf(c), "--tol", "0.5")
        self.assertIn("E_DURATION S02 clip 6.5 vs planned 5 (difference 1.5, tolerance 0.5)", out)
        rc, out = run("reconcile", jf(shots()), jf(c))
        self.assertIn("DURATION S02 clip 6.5 vs planned 5 (difference 1.5)", out); self.assertNotIn("E_DURATION", out)
        self.assertIn("--tol not supplied", out)

    def test_aspect_and_resolution(self):
        c = clips(); c["clips"][0]["width"], c["clips"][0]["height"] = 1920, 1080
        c["clips"][1]["width"], c["clips"][1]["height"] = 720, 1280
        rc, out = run("reconcile", jf(shots()), jf(c))
        self.assertIn("E_ASPECT S01 1920x1080 is not 9:16", out); self.assertIn("E_RESOLUTION S02 720x1280 vs required 1080x1920", out)
        self.assertNotIn("E_ASPECT S02", out)

    def test_silent_clip(self):
        c = clips(); c["clips"][0]["has_audio"] = False
        rc, out = run("reconcile", jf(shots()), jf(c)); self.assertIn("E_NO_AUDIO S01", out)

    def test_metadata_only_note(self):
        rc, out = run("reconcile", jf(shots()), jf(clips())); self.assertIn("frozen frames", out); self.assertIn("UNVERIFIED", out)


SRT_OK = """1
00:00:00,200 --> 00:00:02,800
Lunch in three steps.

2
00:00:03,200 --> 00:00:07,800
Rinse the rice, add one cup.

3
00:00:08,500 --> 00:00:10,500
Press cook.

4
00:00:13,300 --> 00:00:16,300
Fluff and serve.

5
00:00:17,200 --> 00:00:19,800
Link in bio. Sponsored link.
"""


class TestCaptions(unittest.TestCase):
    def test_clean(self):
        rc, out = run("captions", jf(shots()), jf(SRT_OK, ".srt"), "--max-cps", "20")
        self.assertEqual(rc, 0); self.assertIn("OK caption words match planned dialogue+voiceover (20 words", out)

    def test_wrong_word(self):
        rc, out = run("captions", jf(shots()), jf(SRT_OK.replace("add one cup", "add two cups"), ".srt"))
        self.assertEqual(rc, 1); self.assertIn("E_TEXT_DIFF", out); self.assertIn("planned='one cup' captions='two cups'", out)

    def test_overlap_and_order(self):
        srt = SRT_OK.replace("00:00:03,200 --> 00:00:07,800", "00:00:02,500 --> 00:00:07,800")
        rc, out = run("captions", jf(shots()), jf(srt, ".srt")); self.assertIn("E_CUE_OVERLAP cue 2", out)

    def test_cue_end_before_start(self):
        srt = SRT_OK.replace("00:00:08,500 --> 00:00:10,500", "00:00:10,500 --> 00:00:08,500")
        rc, out = run("captions", jf(shots()), jf(srt, ".srt")); self.assertIn("E_CUE_TIME cue 3", out)

    def test_beyond_video(self):
        srt = SRT_OK.replace("00:00:19,800", "00:00:25,000")
        rc, out = run("captions", jf(shots()), jf(srt, ".srt")); self.assertIn("E_CUE_BEYOND_VIDEO cue 5", out)

    def test_reading_speed_limit(self):
        rc, out = run("captions", jf(shots()), jf(SRT_OK, ".srt"), "--max-cps", "5")
        self.assertIn("E_READING_SPEED cue 1 6.92 characters/s (limit 5)", out)
        rc, out = run("captions", jf(shots()), jf(SRT_OK, ".srt")); self.assertIn("--max-cps not supplied", out)

    def test_missing_cue_in_shot(self):
        srt = SRT_OK.replace("""4
00:00:13,300 --> 00:00:16,300
Fluff and serve.

""", "")
        rc, out = run("captions", jf(shots()), jf(srt, ".srt"))
        self.assertIn("E_NO_CAPTION_IN_SHOT S04", out); self.assertIn("E_TEXT_DIFF", out)

    def test_case_punct_ignored_and_vietnamese(self):
        d = shots()
        for s in d["shots"]:
            s["audio"]["voiceover"] = ""
        d["shots"][0]["audio"]["voiceover"] = "Bữa trưa, chỉ ba bước!"
        srt = "1\n00:00:00,000 --> 00:00:02,500\nBỮA TRƯA chỉ ba bước\n"
        rc, out = run("captions", jf(d), jf(srt, ".srt"))
        self.assertIn("OK caption words match", out)
        srt = "1\n00:00:00,000 --> 00:00:02,500\nBua trua chi ba buoc\n"
        rc, out = run("captions", jf(d), jf(srt, ".srt")); self.assertIn("E_TEXT_DIFF", out)

    def test_bad_srt(self):
        rc, out = run("captions", jf(shots()), jf("1\nnot a time\ntext\n", ".srt")); self.assertEqual(rc, 2); self.assertIn("E_INPUT", out)


class TestSummaryAndMinlen(unittest.TestCase):
    def test_summary_counts(self):
        d = shots(); d["shots"][0]["characters"][0]["action"] = "stands there"; del d["shots"][1]["lighting"]
        rc, out = run("validate", jf(d))
        self.assertIn("SUMMARY errors=1 warnings=2", out)  # missing lighting; W_THIN_ACTION + W_STATIC_ACTION

    def test_summary_clean(self):
        rc, out = run("continuity", jf(shots()), jf(BIBLE)); self.assertIn("SUMMARY errors=0 warnings=0", out)

    def test_time_duration_suffix(self):
        rc, out = run("validate", jf(shots())); self.assertIn("TIME S02 3s-8s (5s)", out)

    def test_minlen(self):
        rc, out = run("minlen", "--words", "25", "--max-wps", "3")
        self.assertEqual(rc, 0); self.assertIn("MIN_SECONDS 25 words at 3 words/s needs at least 8.33 s", out)
        rc, out = run("minlen", "--words", "5", "--max-wps", "0"); self.assertEqual(rc, 1); self.assertIn("E_INPUT", out)


if __name__ == "__main__":
    unittest.main()
