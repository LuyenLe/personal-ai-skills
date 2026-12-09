#!/usr/bin/env python3
"""video_calc.py - deterministic checks for short-video planning files (stdlib only).

Subcommands (all read JSON/SRT files; none invents a platform limit):
  validate    SHOTS.json                 schema, timeline, durations, speech rate, action lint
  continuity  SHOTS.json BIBLE.json      continuity between consecutive shots + bible match
  prompts     SHOTS.json BIBLE.json      assemble per-shot image/motion prompts from structured fields
  reconcile   SHOTS.json CLIPS.json      rendered clips vs planned shots (missing/repeated/duration/aspect)
  captions    SHOTS.json FILE.srt        caption timing, overlap, reading speed, text vs spoken lines
  minlen      --words N --max-wps X      minimum seconds N words need at X words/s (no hand division)

Every command except minlen ends with a SUMMARY line counting printed error and warning lines.

Output lines: OK / NOTE / UNKNOWN / W_* (warning) / E_* (error). Exit code 0 = no E_, 1 = at least
one E_, 2 = unreadable input. Limits (max duration, words/second, chars/second, tolerance) are used
only when supplied by the owner (meta field or flag); otherwise the value is printed and a NOTE says
no limit was supplied.
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata

REQ_SHOT = ["id", "duration_s", "location", "characters", "camera_angle", "camera_movement",
            "composition", "lighting", "props", "background", "audio", "transition"]
REQ_CHAR = ["id", "position", "action"]
STATE_WORDS = ["feels", "feeling", "vibe", "mood", "emotional", "nostalgic", "looks happy",
               "looks sad", "is sad", "is happy", "is excited", "is angry", "thinking about",
               "atmosphere of", "conveys", "expresses", "radiates"]
STATIC_FULL = [r"(stands?|standing)( there| still)?", r"(sits?|sitting)( there| still)?",
               r"poses?|posing", r"(looks?|looking|stares?|staring) (at|into) (the )?camera",
               r"smiles?|smiling", r"waits?|waiting", r"is present", r"in frame"]


TOTALS = {"E": 0, "W": 0}


class Out:
    def __init__(self):
        self.errors = 0

    def p(self, line):
        print(line)
        if line.startswith("E_"):
            self.errors += 1
            TOTALS["E"] += 1
        elif line.startswith("W_"):
            TOTALS["W"] += 1


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        print("E_INPUT cannot read %s: %s" % (path, exc))
        sys.exit(2)


def norm(s):
    return unicodedata.normalize("NFC", str(s)).strip().lower()


def words(s):
    return re.findall(r"\w+", norm(s))


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) != float("inf")


def spoken(shot):
    a = shot.get("audio") or {}
    return " ".join(str(a.get(k) or "") for k in ("dialogue", "voiceover")).strip()


def fmt(x):
    return ("%.2f" % x).rstrip("0").rstrip(".") if isinstance(x, float) else str(x)


def timeline(shots):
    t, rows = 0.0, []
    for s in shots:
        d = s.get("duration_s")
        d = d if num(d) else 0.0
        rows.append((s.get("id"), t, t + d))
        t += d
    return rows, t


def cmd_validate(a):
    o = Out()
    d = load(a.shots)
    meta, shots = d.get("meta") or {}, d.get("shots")
    if not isinstance(shots, list) or not shots:
        o.p("E_NO_SHOTS shots must be a non-empty list")
        return o.errors
    seen = set()
    for i, s in enumerate(shots):
        sid = s.get("id", "#%d" % (i + 1))
        for k in REQ_SHOT:
            if k == "props":
                continue
            if k not in s or s[k] in (None, "", []):
                o.p("E_MISSING_FIELD %s.%s" % (sid, k))
        if "props" not in s:
            o.p("E_MISSING_FIELD %s.props (use [] if none)" % sid)
        if sid in seen:
            o.p("E_DUPLICATE_ID %s" % sid)
        seen.add(sid)
        dur = s.get("duration_s")
        if not num(dur) or dur <= 0:
            o.p("E_BAD_DURATION %s duration_s=%r" % (sid, dur))
        chars = s.get("characters")
        if isinstance(chars, list):
            for c in chars:
                for k in REQ_CHAR:
                    if not c.get(k):
                        o.p("E_MISSING_FIELD %s.characters[%s].%s" % (sid, c.get("id", "?"), k))
                act = norm(c.get("action", ""))
                if act:
                    if len(words(act)) < 3:
                        o.p("W_THIN_ACTION %s %s: %r" % (sid, c.get("id"), c.get("action")))
                    if any(re.search(r"\b%s\b" % re.escape(w), act) for w in STATE_WORDS):
                        o.p("W_STATE_WORD %s %s: action names a state, not an observable movement: %r"
                            % (sid, c.get("id"), c.get("action")))
                    if any(re.fullmatch(p, act.strip(" .")) for p in STATIC_FULL):
                        o.p("W_STATIC_ACTION %s %s: static pose, not an action: %r"
                            % (sid, c.get("id"), c.get("action")))
    rows, total = timeline(shots)
    for sid, t0, t1 in rows:
        o.p("TIME %s %ss-%ss (%ss)" % (sid, fmt(t0), fmt(t1), fmt(t1 - t0)))
    o.p("TOTAL_DURATION_S %s (shots: %d)" % (fmt(total), len(shots)))
    target = meta.get("target_duration_s")
    if num(target):
        diff = total - target
        tol = a.tol
        if abs(diff) > tol:
            o.p("E_TARGET_MISMATCH total %s vs target %s (difference %s, tolerance %s)"
                % (fmt(total), fmt(target), fmt(diff), fmt(tol)))
        else:
            o.p("OK target_duration_s %s met within tolerance %s" % (fmt(target), fmt(tol)))
    else:
        o.p("UNKNOWN meta.target_duration_s not given")
    mx = meta.get("max_duration_s")
    if num(mx):
        o.p(("E_OVER_MAX_DURATION total %s > max %s" % (fmt(total), fmt(mx))) if total > mx
            else "OK total %s <= owner-supplied max_duration_s %s" % (fmt(total), fmt(mx)))
    else:
        o.p("UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)")
    wps_lim = meta.get("max_wps")
    for s in shots:
        txt = spoken(s)
        dur = s.get("duration_s")
        if txt and num(dur) and dur > 0:
            n = len(words(txt))
            wps = n / dur
            line = "%s %d words / %ss = %.2f words/s" % (s.get("id"), n, fmt(dur), wps)
            if num(wps_lim) and wps > wps_lim:
                o.p("E_SPEECH_TOO_FAST %s (owner limit %s words/s)" % (line, fmt(wps_lim)))
            else:
                o.p("SPEECH " + line)
    if not num(wps_lim) and any(spoken(s) for s in shots):
        o.p("NOTE meta.max_wps not supplied: speech rates printed, none judged. Words are whitespace-separated tokens "
            "(syllables for Vietnamese); test with the actual voice.")
    cta = meta.get("cta_shot")
    if cta:
        row = [r for r in rows if r[0] == cta]
        if row:
            o.p("CTA %s starts at %ss of %ss total" % (cta, fmt(row[0][1]), fmt(total)))
        else:
            o.p("E_CTA_SHOT_NOT_FOUND %s" % cta)
    else:
        o.p("UNKNOWN meta.cta_shot not given (CTA placement unchecked)")
    o.p("NOTE action lint uses English word lists only; a clean lint is not proof that actions are observable.")
    return o.errors


def char_map(shot):
    return {c.get("id"): c for c in (shot.get("characters") or []) if isinstance(c, dict)}


def cmd_continuity(a):
    o = Out()
    d, b = load(a.shots), load(a.bible)
    shots = d.get("shots") or []
    bible = {c.get("id"): c for c in b.get("characters", [])}
    prev = None
    unk = 0
    for s in shots:
        sid = s.get("id")
        chg = [norm(x) for x in (s.get("changes") or [])]
        cm = char_map(s)
        for cid, c in cm.items():
            if cid not in bible:
                o.p("E_BIBLE_CHAR %s: character %s not in bible" % (sid, cid))
                continue
            bc = bible[cid]
            if c.get("clothing") and bc.get("clothing") and norm(c["clothing"]) != norm(bc["clothing"]) \
                    and "clothing" not in chg:
                o.p("W_BIBLE_CLOTHING %s %s: %r differs from bible %r (declare 'clothing' in changes if intended)"
                    % (sid, cid, c["clothing"], bc["clothing"]))
            allowed = {norm(x) for x in (s.get("props") or [])} | {norm(x) for x in bc.get("default_props", [])}
            if prev is not None:
                pc = char_map(prev).get(cid)
                if pc:
                    allowed |= {norm(x) for x in (pc.get("holding") or [])}
            for item in c.get("holding") or []:
                if norm(item) not in allowed and "props" not in chg:
                    o.p("W_PROP_ORIGIN %s %s holds %r never introduced (not in props, bible or previous shot)"
                        % (sid, cid, item))
            for k in ("facing", "side", "clothing"):
                if k not in c:
                    unk += 1
        if prev is not None and (prev.get("scene") == s.get("scene")):
            pid = prev.get("id")
            if norm(prev.get("location", "")) != norm(s.get("location", "")) and "location" not in chg:
                o.p("W_CONT_LOCATION %s->%s location changes inside scene %s without 'location' in changes"
                    % (pid, sid, s.get("scene")))
            same_loc = norm(prev.get("location", "")) == norm(s.get("location", ""))
            if same_loc and prev.get("time_of_day") and s.get("time_of_day") \
                    and norm(prev["time_of_day"]) != norm(s["time_of_day"]) and "time_of_day" not in chg:
                o.p("W_CONT_TIME %s->%s time_of_day %r -> %r" % (pid, sid, prev["time_of_day"], s["time_of_day"]))
            if same_loc and norm(prev.get("lighting", "")) != norm(s.get("lighting", "")) and "lighting" not in chg:
                o.p("W_CONT_LIGHTING %s->%s lighting %r -> %r (declare 'lighting' in changes if intended)"
                    % (pid, sid, prev.get("lighting"), s.get("lighting")))
            pcm = char_map(prev)
            for cid, c in cm.items():
                p = pcm.get(cid)
                if not p:
                    continue
                if p.get("clothing") and c.get("clothing") and norm(p["clothing"]) != norm(c["clothing"]) \
                        and "clothing" not in chg:
                    o.p("E_CONT_CLOTHING %s->%s %s: %r -> %r" % (pid, sid, cid, p["clothing"], c["clothing"]))
                if p.get("facing") and c.get("facing") and {norm(p["facing"]), norm(c["facing"])} == {"left", "right"} \
                        and "axis" not in chg:
                    o.p("W_CONT_AXIS %s->%s %s facing %s -> %s (screen direction flips; declare 'axis' in changes if intended)"
                        % (pid, sid, cid, p["facing"], c["facing"]))
                if p.get("side") and c.get("side") and norm(p["side"]) != norm(c["side"]) and "position" not in chg:
                    o.p("W_CONT_POSITION %s->%s %s screen side %s -> %s" % (pid, sid, cid, p["side"], c["side"]))
                ph, ch = {norm(x) for x in p.get("holding") or []}, {norm(x) for x in c.get("holding") or []}
                if ph != ch and "props" not in chg:
                    o.p("W_CONT_PROPS %s->%s %s holding changes %s -> %s (declare 'props' in changes if intended)"
                        % (pid, sid, cid, sorted(ph), sorted(ch)))
        prev = s
    if unk:
        o.p("NOTE %d optional continuity fields (facing/side/clothing) absent: those checks were skipped" % unk)
    o.p("NOTE script checks only consecutive shots of the same scene and only the fields given; it cannot see the rendered pictures.")
    o.p("DONE continuity: %d shots, %d errors" % (len(shots), o.errors))
    return o.errors


def cmd_prompts(a):
    o = Out()
    d, b = load(a.shots), load(a.bible)
    meta = d.get("meta") or {}
    bible = {c.get("id"): c for c in b.get("characters", [])}
    envs = {norm(e.get("name", "")): e for e in b.get("environments", [])}
    neg = b.get("negative") or ""
    aspect = meta.get("aspect")
    if not aspect:
        o.p("UNKNOWN meta.aspect not given: left out of prompts")
    for s in d.get("shots", []):
        sid = s.get("id")
        parts, motion = [], []
        for cid, c in char_map(s).items():
            bc = bible.get(cid)
            if not bc or not bc.get("descriptor"):
                o.p("E_NO_DESCRIPTOR %s: character %s has no bible descriptor" % (sid, cid))
                continue
            parts.append("%s (%s)" % (bc["descriptor"], c.get("position", "")))
            motion.append("%s: %s" % (cid, c.get("action", "")))
        env = envs.get(norm(s.get("location", "")))
        place = (env or {}).get("descriptor") or s.get("location", "")
        if not env:
            o.p("NOTE %s: location %r has no environment entry in bible; location name used as-is" % (sid, s.get("location")))
        img = "; ".join(parts + [place, "background: %s" % s.get("background", ""),
                                 "camera: %s, %s" % (s.get("camera_angle", ""), s.get("composition", "")),
                                 "lighting: %s" % s.get("lighting", ""),
                                 "props: %s" % ", ".join(s.get("props") or []) if s.get("props") else "props: none"])
        if aspect:
            img += "; aspect ratio %s" % aspect
        mot = "; ".join(motion + ["camera movement: %s" % s.get("camera_movement", ""),
                                  "duration %ss" % fmt(s.get("duration_s"))])
        o.p("%s IMAGE: %s" % (sid, img))
        o.p("%s MOTION: %s" % (sid, mot))
        o.p("%s NEGATIVE: %s" % (sid, neg or "UNKNOWN (none in bible)"))
    o.p("NOTE prompts are assembled verbatim from the files; tool-specific syntax, limits and reference-image support are not applied.")
    return o.errors


def cmd_reconcile(a):
    o = Out()
    d, c = load(a.shots), load(a.clips)
    shots, meta = d.get("shots") or [], d.get("meta") or {}
    clips = c.get("clips") or []
    planned = [s.get("id") for s in shots]
    pdur = {s.get("id"): s.get("duration_s") for s in shots}
    count = {}
    for cl in clips:
        count[cl.get("shot_id")] = count.get(cl.get("shot_id"), 0) + 1
    for sid in planned:
        if sid not in count:
            o.p("E_MISSING_SHOT %s has no rendered clip" % sid)
    for sid, n in count.items():
        if sid not in pdur:
            o.p("E_UNKNOWN_SHOT %s is not in the shot list" % sid)
        elif n > 1:
            o.p("E_REPEATED_SHOT %s appears %d times" % (sid, n))
    order = [x.get("shot_id") for x in clips if x.get("shot_id") in pdur]
    first = [x for i, x in enumerate(order) if x not in order[:i]]
    if first != [p for p in planned if p in first]:
        o.p("E_ORDER clip order %s differs from planned order" % first)
    for cl in clips:
        sid = cl.get("shot_id")
        if sid in pdur and num(cl.get("duration_s")) and num(pdur[sid]):
            diff = cl["duration_s"] - pdur[sid]
            if a.tol is not None and abs(diff) > a.tol:
                o.p("E_DURATION %s clip %s vs planned %s (difference %s, tolerance %s)"
                    % (sid, fmt(cl["duration_s"]), fmt(pdur[sid]), fmt(diff), fmt(a.tol)))
            else:
                o.p("DURATION %s clip %s vs planned %s (difference %s)" % (sid, fmt(cl["duration_s"]), fmt(pdur[sid]), fmt(diff)))
        elif sid in pdur:
            o.p("UNKNOWN %s clip duration_s missing" % sid)
        w, h = cl.get("width"), cl.get("height")
        asp = meta.get("aspect")
        if asp and num(w) and num(h):
            try:
                aw, ah = [int(x) for x in str(asp).split(":")]
                if w * ah != h * aw:
                    o.p("E_ASPECT %s %sx%s is not %s" % (sid, w, h, asp))
            except ValueError:
                o.p("E_INPUT meta.aspect %r is not W:H" % asp)
        res = meta.get("resolution")
        if res and num(w) and num(h) and "%dx%d" % (w, h) != str(res):
            o.p("E_RESOLUTION %s %sx%s vs required %s" % (sid, w, h, res))
        if "has_audio" in cl and cl["has_audio"] is False and spoken(next((s for s in shots if s.get("id") == sid), {})):
            o.p("E_NO_AUDIO %s has spoken lines planned but the clip reports no audio" % sid)
    if a.tol is None:
        o.p("NOTE --tol not supplied: duration differences printed, none judged.")
    o.p("NOTE metadata only: frozen frames, artifacts, identity drift and lip sync need the clip itself (view frames or play it); until then they are UNVERIFIED.")
    o.p("DONE reconcile: %d planned, %d clips, %d errors" % (len(planned), len(clips), o.errors))
    return o.errors


def ts(s):
    m = re.fullmatch(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})", s.strip())
    if not m:
        raise ValueError("bad timestamp %r" % s)
    h, mi, se, ms = m.groups()
    return int(h) * 3600 + int(mi) * 60 + int(se) + int(ms.ljust(3, "0")) / 1000.0


def parse_srt(text):
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n").strip()):
        lines = [l for l in block.split("\n") if l.strip() != ""]
        if len(lines) < 2:
            continue
        i = 1 if re.fullmatch(r"\d+", lines[0].strip()) else 0
        m = re.fullmatch(r"\s*(\S+)\s*-->\s*(\S+)\s*", lines[i])
        if not m:
            raise ValueError("bad cue header %r" % lines[i])
        cues.append((ts(m.group(1)), ts(m.group(2)), " ".join(lines[i + 1:])))
    return cues


def cmd_captions(a):
    o = Out()
    d = load(a.shots)
    shots = d.get("shots") or []
    try:
        with open(a.srt, encoding="utf-8") as fh:
            cues = parse_srt(fh.read())
    except (OSError, ValueError) as exc:
        print("E_INPUT cannot read captions %s: %s" % (a.srt, exc))
        sys.exit(2)
    rows, total = timeline(shots)
    prev_end = None
    for i, (s0, s1, txt) in enumerate(cues, 1):
        if s1 <= s0:
            o.p("E_CUE_TIME cue %d ends (%.3f) at or before it starts (%.3f)" % (i, s1, s0))
        if prev_end is not None and s0 < prev_end:
            o.p("E_CUE_OVERLAP cue %d starts %.3f before previous cue ends %.3f" % (i, s0, prev_end))
        if s1 > total + 1e-9:
            o.p("E_CUE_BEYOND_VIDEO cue %d ends %.3f after total %s" % (i, s1, fmt(total)))
        dur = s1 - s0
        if dur > 0:
            cps = len(re.sub(r"\s", "", txt)) / dur
            line = "cue %d %.2f characters/s" % (i, cps)
            if a.max_cps is not None and cps > a.max_cps:
                o.p("E_READING_SPEED %s (limit %s)" % (line, fmt(a.max_cps)))
            else:
                o.p("CPS " + line)
        prev_end = s1
    if a.max_cps is None:
        o.p("NOTE --max-cps not supplied: reading speeds printed, none judged.")
    for sid, t0, t1 in rows:
        sh = next(s for s in shots if s.get("id") == sid)
        if spoken(sh) and not any(c0 < t1 and c1 > t0 for c0, c1, _ in cues):
            o.p("E_NO_CAPTION_IN_SHOT %s has spoken lines but no cue overlaps %ss-%ss" % (sid, fmt(t0), fmt(t1)))
    exp = words(" ".join(spoken(s) for s in shots))
    got = words(" ".join(t for _, _, t in cues))
    sm = difflib.SequenceMatcher(a=exp, b=got, autojunk=False)
    diffs = [op for op in sm.get_opcodes() if op[0] != "equal"]
    for tag, i1, i2, j1, j2 in diffs:
        o.p("E_TEXT_DIFF %s planned=%r captions=%r" % (tag, " ".join(exp[i1:i2]), " ".join(got[j1:j2])))
    if not diffs:
        o.p("OK caption words match planned dialogue+voiceover (%d words, case/punctuation ignored)" % len(exp))
    o.p("DONE captions: %d cues, %d errors" % (len(cues), o.errors))
    return o.errors


def cmd_minlen(a):
    if a.max_wps <= 0 or a.words < 0:
        print("E_INPUT --words must be >= 0 and --max-wps > 0")
        return 1
    print("MIN_SECONDS %d words at %s words/s needs at least %.2f s" % (a.words, fmt(a.max_wps), a.words / a.max_wps))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("validate"); p.add_argument("shots"); p.add_argument("--tol", type=float, default=0.0)
    p = sub.add_parser("continuity"); p.add_argument("shots"); p.add_argument("bible")
    p = sub.add_parser("prompts"); p.add_argument("shots"); p.add_argument("bible")
    p = sub.add_parser("reconcile"); p.add_argument("shots"); p.add_argument("clips"); p.add_argument("--tol", type=float, default=None)
    p = sub.add_parser("captions"); p.add_argument("shots"); p.add_argument("srt"); p.add_argument("--max-cps", type=float, default=None)
    p = sub.add_parser("minlen"); p.add_argument("--words", type=int, required=True); p.add_argument("--max-wps", type=float, required=True)
    a = ap.parse_args(argv)
    rc = {"validate": cmd_validate, "continuity": cmd_continuity, "prompts": cmd_prompts,
          "reconcile": cmd_reconcile, "captions": cmd_captions, "minlen": cmd_minlen}[a.cmd](a)
    if a.cmd != "minlen":
        print("SUMMARY errors=%d warnings=%d (counts of printed error and warning lines)" % (TOTALS["E"], TOTALS["W"]))
    return 1 if rc else 0


if __name__ == "__main__":
    sys.exit(main())
