# Scheduling the daily job (macOS)

This uses `launchd`, the Mac-native way to run background jobs — more reliable than
`cron` on macOS, which often gets blocked by privacy permissions for scheduled tasks.

## 1. Place the project somewhere unrestricted

Put the whole `CallInsights/` folder directly in your home folder:

```
~/CallInsights/
```

Avoid nesting it inside Desktop, Documents, or Downloads — macOS requires extra
permission grants for background processes to touch those folders, which silently
breaks unattended jobs. `~/CallInsights/` sidesteps that entirely.

## 2. Run setup once

```bash
cd ~/CallInsights
chmod +x setup.sh run_daily.sh
./setup.sh
```

## 3. Test manually before scheduling anything

Drop a real recording into `recordings/`, then run:

```bash
./run_daily.sh
```

Check `daily_run.log` and `insights/` to confirm it actually produced a report.
**Don't skip this step** — it catches auth issues (make sure `claude` works and
you're logged in) and permission issues before they fail silently in the background.

## 4. Install the scheduled job

```bash
cp com.dhwani.callinsights.daily.plist ~/Library/LaunchAgents/
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.dhwani.callinsights.daily.plist
```

(If `bootstrap` errors out because it's already loaded, or you're on an older macOS
version where it's unsupported, use the older equivalent instead:
`launchctl load ~/Library/LaunchAgents/com.dhwani.callinsights.daily.plist`)

The job runs daily at 9 PM by default. To change the time, edit the `Hour`/`Minute`
values in the `.plist` file, then reload:

```bash
launchctl bootout gui/$(id -u)/com.dhwani.callinsights.daily
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.dhwani.callinsights.daily.plist
```

## 5. Your daily routine going forward

1. Drop the day's recordings into `recordings/` as they come in (or all at once).
2. At 9 PM, the job runs automatically: transcribes, analyzes, writes the report.
3. Check `insights/` for `Call Insights - <date>.md`.
4. Clear out `recordings/` before tomorrow (or leave it — transcribe.py reprocesses
   whatever's there each run regardless).

## Troubleshooting

- **Nothing happens at the scheduled time**: check `/tmp/callinsights.err.log` and
  `daily_run.log` inside the project folder.
- **`claude: command not found`**: the wrapper script sources `.zprofile`/`.zshrc` to
  pick up your PATH, but if `claude` was installed via nvm or a non-standard location,
  you may need to add an explicit `export PATH=...` line near the top of `run_daily.sh`.
- **Your Mac was asleep at 9 PM**: launchd will run the job shortly after wake, not
  skip it — but if the Mac was fully shut down, it won't run until next time it's on
  at or past the scheduled hour.
