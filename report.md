# Investigation Report: Suspicious Login to "dana"

**Severity:** Critical
**Data:** Simulated logs, created for this project

## What happened
Four failed logins to the account "dana" were followed by a
successful login. All five came from the same external IP address,
203.0.113.50, within 8 seconds.

## Timeline
- 02:14:01 to 02:14:07: 4 failed logins
- 02:14:09: successful login

## Assessment
This is a likely brute force attack, and the account may be
compromised. The speed suggests an automated tool.
The log alone cannot prove who logged in.

## Recommended actions
1. Disable active sessions and reset the password.
2. Ask dana whether the login was hers.
3. Enable multi-factor authentication (MFA).
4. Block the IP address and check what the account did after 02:14:09.
