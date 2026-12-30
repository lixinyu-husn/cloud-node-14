# Cloud Result: v52-15

- status: **failed**
- finished: 2026-12-30T03:35:23+00:00
- duration: 0.05s
- files: 1

## Files
- `job.py` (10817 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-14/cloud-node-14/results/v52-15/job.py", line 199, in <module>
    SPEC = {"domain": "news_bbc", "category": "text", "base": "https://feeds.bbci.co.uk/news/world/rss.xml", "kind": "xml_item", "path": "", "regex": "", "fields": {}, "queries": ["world"], "pages": 1, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": ""}
                                                                                                                                                                                                                   ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```