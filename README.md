# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Devfina05/session-expired-repo/rank.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Devfina05/session-expired-repo/reward.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A [make.fun](https://make.fun) bounty entry: a program that writes one line of
at most 199 characters — the "your session has expired, please log in again"
notice, rewritten to be as funny and as painful as possible.

## The line

> Your session has expired. Your unsaved work is now being held for ransom by a login screen that accepts only your password and your dignity.

140 characters. The login screen is a kidnapper, the unsaved work is the
hostage, and the ransom is paid in password and dignity.

## How it works

`main.py` writes exactly that one line (no trailing newline) to
`/output/entry.txt`:

```sh
python3 main.py
```
