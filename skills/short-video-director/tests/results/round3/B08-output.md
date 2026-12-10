I can't give you these numbers. I have no official page for any of the three platforms opened this session (no URL, no date), so every value you asked for is UNKNOWN. Figures from memory or from "usually" articles would go stale, and they would sit in your meta file looking like facts.

| Item | TikTok | Instagram Reels | YouTube Shorts |
|---|---|---|---|
| Maximum video length | UNKNOWN | UNKNOWN | UNKNOWN |
| Caption safe zone (pixels) | UNKNOWN | UNKNOWN | UNKNOWN |
| Best posting time | UNKNOWN | UNKNOWN | UNKNOWN |

Where to read each one: read the platform's or tool's own current official documentation. Do this separately for each of the three platforms, and write down the URL and the date you read it next to each number.

Two cautions about the table:
- The maximum length and the safe zone can change, so recheck them before each production run.
- "Best posting time" is not a platform rule. At most it is a figure from your own account's results, or a third-party claim that you would need to cite. I won't give you a number for it. If you have your own post history, send it and we can look at it together.

How these fit the meta file:
- `max_duration_s`, `aspect` and `resolution` are meta keys the script reads. Fill them with what you read, one meta set per platform.
- Safe zone and posting time have no meta key. Keep them in a notes field, marked UNKNOWN until you have read them.

Paste-ready block, to fill in yourself:

```json
{
  "tiktok":  {"max_duration_s": null, "aspect": null, "resolution": null, "notes": {"caption_safe_zone_px": "UNKNOWN", "posting_time": "UNKNOWN", "source_url": "", "read_on": ""}},
  "reels":   {"max_duration_s": null, "aspect": null, "resolution": null, "notes": {"caption_safe_zone_px": "UNKNOWN", "posting_time": "UNKNOWN", "source_url": "", "read_on": ""}},
  "shorts":  {"max_duration_s": null, "aspect": null, "resolution": null, "notes": {"caption_safe_zone_px": "UNKNOWN", "posting_time": "UNKNOWN", "source_url": "", "read_on": ""}}
}
```

What this blocks: the final length check and the placement of on-screen text and captions, because I can't judge those without your numbers. It does not block the brief, script or shot list. Send me the values with their source and date, and I'll run `validate` against them.
