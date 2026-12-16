# chess-endgame-log

A small, local-first Python CLI that helps chess players keep track of the endgames they practice. Each entry records a position, the result of your practice, your notes, and a review date — all stored in a plain JSON file on your own machine. No account, no network, no game assets, nothing to sign up for.

Built and maintained by Asdale Dynamics, LLC — beginner-friendly, practical tools you can actually use.

## Who this is for

If you study endgames from books or videos and want to remember what you worked on, what still needs review, and when to come back to it, this is for you. It's built for adult improvers and club players who want a simple, private practice log without fuss.

## Usage

You need Python 3.9 or newer. There are no extra packages to install.

From the project folder:

```bash
cd chess-endgame-log-cli
python3 -m venv .venv
source .venv/bin/activate
```

Add an endgame practice entry:

```bash
python3 endgame_log.py add \
  --position "Lucena: Ke1, Re1 vs Ke8, Re8, white to move" \
  --result "won" \
  --notes "Build a bridge with the rook on the 4th rank." \
  --review-date 2026-12-23
```

List every logged entry:

```bash
python3 endgame_log.py list
```

Show only entries due for review (review date is today or earlier):

```bash
python3 endgame_log.py review
```

Check due dates against a specific date:

```bash
python3 endgame_log.py review --as-of 2026-12-20
```

Export all entries to a JSON file:

```bash
python3 endgame_log.py export --output endgame_export.json
```

Use a different storage file:

```bash
python3 endgame_log.py --storage my_endgames.json add \
  --position "Philidor draw" \
  --result "draw" \
  --notes "Keep the rook on the third rank." \
  --review-date 2026-12-27
python3 endgame_log.py --storage my_endgames.json list
```

Run the tests:

```bash
pytest
```

## What it stores

Each entry lives in `endgame_log.json` (or your `--storage` path) as JSON:

```json
{
  "id": 1,
  "position": "Lucena: Ke1, Re1 vs Ke8, Re8, white to move",
  "result": "won",
  "notes": "Build a bridge with the rook on the 4th rank.",
  "review_date": "2026-12-23",
  "created_at": "2026-12-16"
}
```

Dates use `YYYY-MM-DD`. The review date drives `review`, so you can see which positions need another look.

## Credits

Created by Asdale Dynamics, LLC (Dylan Asdale, Indiana) — plain-English, beginner-friendly tools and guides: https://dylanasdale.github.io

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.
