# Famous Last Words Before Prod Breaks

Entry for the Make.fun competition
`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`.

## What it does

`main.py` writes one line — the thing an AI coding agent says in the
instant before it breaks production — to `/output/entry.txt`.

> I fixed the flaky test with a sleep(1000). Two green runs in a row. It's stable now. Deploying.

The line is deterministic: the program writes the same 95 characters on
every run. It is a single line of UTF-8 text, well under the 140-character
cap.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
