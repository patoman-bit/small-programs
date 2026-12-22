# Small Programs

Small Python programs I'm building to practice and keep a record of
steady work. Everything runs locally and uses only the Python
standard library — no installs, no data sent anywhere.

## Security tools

1. **password_strength.py** — estimates password strength and entropy.
   The password is typed hidden and is never stored.
2. **log_analyzer.py** — counts failed logins in a log file and flags
   IP addresses over a threshold. Try it on `examples/sample.log`.
3. **file_hash_checker.py** — prints a file's SHA-256 hash, or checks
   it against an expected hash to spot tampering/corruption.

## Everyday tools

4. **budget_tracker.py** — logs expenses to a CSV and totals them by category.
5. **job_tracker.py** — tracks job applications (company, role, date, status) in a CSV.
6. **unit_converter.py** — miles/km, Fahrenheit/Celsius, pounds/kg.
7. **file_organizer.py** — plans how to sort a folder by file type.
   Dry-run by default; nothing moves unless you pass `--apply`.
8. **pomodoro.py** — 25-minute focus timer with 5-minute breaks.

## Run

```bash
python3 password_strength.py
python3 log_analyzer.py examples/sample.log
python3 file_hash_checker.py README.md
python3 budget_tracker.py add 2026-12-21 food 12.50 lunch
python3 budget_tracker.py
python3 job_tracker.py add "Example Co" Helper 2026-12-21
python3 job_tracker.py
python3 unit_converter.py mi_to_km 5
python3 file_organizer.py ~/Downloads
python3 pomodoro.py 2
```

## Test

```bash
python3 -m unittest discover -s tests -v
```

## What I learned

- Why length matters more than complexity for password entropy
- How repeated failed logins show up in auth logs
- How SHA-256 hashes verify a file hasn't changed
- Reading/writing CSV files for trackers
- Planning file moves safely with a dry run before applying them
