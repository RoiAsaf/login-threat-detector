# Login Threat Detector

A small Python tool that reads login logs and flags suspicious activity.
All log data in this project is simulated.

## What it detects
| Alert | Meaning |
|---|---|
| ALERT | 3 failed logins for one user (possible brute force) |
| CRITICAL | A successful login after 3 or more failures |
| SPRAYING | One IP address failed on 3 different users |
| NIGHT LOGIN | A login before 06:00 from outside the office network |

## Run
```
python detector.py
```

## Test
```
python -m pip install pytest
python -m pytest
```

## Example investigation
See [report.md](report.md) for a short report on one of the alerts.

## Known limitations
- Failures are counted without a time window.
- The office network is assumed to be 192.168.x.x.
- The log format is fixed: time, user, IP, result.
