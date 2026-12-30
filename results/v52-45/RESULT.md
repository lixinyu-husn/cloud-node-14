# Cloud Result: v52-45

- status: **failed**
- finished: 2026-12-30T03:32:11+00:00
- duration: 0.19s
- files: 1

## Files
- `job.py` (10987 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-14/cloud-node-14/results/v52-45/job.py", line 199, in <module>
    SPEC = {"domain": "software_gitcode", "category": "software", "base": "https://api.gitcode.com/api/v5/search/repositories?q={q}&per_page=50&page={p}", "kind": "json_list", "path": {"id": "full_name", "title": "full_name", "summary": "description", "url": "html_url"}, "regex": "", "fields": {}, "queries": ["AI", "python", "开源"], "pages": 2, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": "v51 401，云端重试"}
                                                                                                                                                                                                                                                                                                                                                                     ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```