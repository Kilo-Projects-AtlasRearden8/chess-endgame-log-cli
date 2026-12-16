Problem: Chess players who practice endgames have no lightweight local tool to log positions they study. A real example: a club player working through Lucena rook endgames wants to record "White: Ke1, Re1; Black: Ke8, Re8; White to move, wins with 1. Re7+!", mark the result as "understood" or "needs review", add notes about the key idea (build a bridge with the rook), and set a review date a week later. Today this has no dedicated place in a simple CLI.

Who: Adult improvers and club players (roughly 800-1800 USCF) who study endgames from books or videos and want a personal practice log.

Today: They write positions on paper or in a generic notes app, which makes searching past positions hard, and they forget which positions need review because there is no review-date tracking or reminder data.

Alternatives: (1) Lichess analysis board — lets you set up a position and analyze with the engine, but does not store a personal practice log with notes and review dates locally; (2) Chessable courses — track progress through their own lessons only, not arbitrary positions you study elsewhere, and require an internet account.

Why this wins: A tiny Python CLI that stores position, result, notes, and review date in local JSON, with export, works offline, needs no account, and is beginner-friendly with tested entry logic.

VERDICT: BUILD
