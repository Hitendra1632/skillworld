## Summary

```diff
 main(argv, out)
   parse args
+    --json (store_true)
   load_tasks
-  print(format_text(tasks))
+  formatter = format_json if --json else format_text
+  print(formatter(tasks))
```

New function:

```text
format_json(tasks) -> json.dumps(tasks, ensure_ascii=False)
```

## Evidence

- **Before:** `taskbox list --file t.json --json` -> `error: unrecognized arguments: --json` (4 errors, 1 failure in the new tests; see tdd-red-run.txt)
  **After:** same command prints `[{"id": 1, "title": "café", "done": true}]`; 7/7 tests pass (tdd-green-run.txt)

```text
test_json_matches_input_tasks : fail -> pass
test_json_empty_list          : fail -> pass   ("[]\n")
test_json_keeps_non_ascii     : fail -> pass
test_help_mentions_json       : fail -> pass
```

## Merge Danger

**Door:** two-way. New optional flag; default output is byte-identical and covered by a test. Revert is a plain `git revert`.

**Blast Radius:** small

Possible ramification: consumers who start parsing `--json` will see tracebacks (not JSON) on a missing or malformed file; and non-UTF-8 stdout can raise `UnicodeEncodeError`. Both tracked as follow-ups in review.md.
