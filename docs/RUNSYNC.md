# RunSync 4 handover

Personal pilot · 27 December 2026 · Melbourne time

**Last observed state** — two successful manual cloud saves. A single time-based runCloud trigger was visible. The first unattended refresh is pending verification. A successful manual refresh does not prove unattended operation.

## How the parts fit together

1. The watch records an activity. A phone or another Garmin sync method gets it to Garmin Connect. Until that happens the cloud reader cannot see the run.
2. Google Apps Script runs the private project under the owner's account. The timer calls `runCloud` about every 30 minutes. The code exits outside 06:00–22:59 Melbourne time. At 23:00 it stops checking until the next morning. This is polling, so a delay is normal.
3. `previewRefresh` checks consent, locks out concurrent runs, checks file ownership and privacy, then calls `poll_`. The script exchanges the personal key for a short-lived access token. It reads activity summaries, sleep, HRV, daily summaries and running VO₂ max. For eligible recent runs it retrieves original activity archives and reads lap fields from FIT data. No Garmin workouts are written by this script.
4. The script updates the same two private files in the root of My Drive. The report is written first. The dashboard follows separately, so compare both timestamps. Neither Windows nor Drive for desktop is needed for this cloud path.
5. ChatGPT's scheduled reviews still expect the older Windows report. Cloud collection does not change those instructions or send coaching messages by itself.
6. The Windows uploader remains responsible for creating and scheduling workouts. Garmin Connect syncs them to the watch. Keep one writer. The Windows daily job can also shorten eligible workouts when AUTO is enabled.

## History and evidence

- **November to early December** — the shared [calendar](../calendar.ics) carried planned sessions. Watch files and runner feedback supported retrospective reviews. Calendar dates alone never prove completion.
- **23 December** — Windows uploader and RunSync 3 daily review pilot. The local Garmin session is protected by the Windows user account. The 07:00 interactive task needs the computer and signed-in user. Enabling reviews with SHARE saves the preference. An unavailable Drive for desktop folder can leave the shared report stale. A successful local write alone does not confirm cloud sync.
- **24 December** — Cloud Lab tested a separate personal read-only route with synthetic data. The Windows session remained on the laptop.
- **27 December** — guided interval workout reached the watch via Windows. A progressive warm-up and timed recoveries worked. Live pace lag made narrow alerts hard to follow. The [roadmap](../roadmap.html) distinguishes observed activities from calendar targets. Private history stays outside this repo.
- **Cloud setup** — a combined script initially failed to parse. Replacing incompatible syntax fixed the save. The owner ran checkInstallation, configured the manifest, transferred the key into user properties and ran a manual preview. The first save at 14:40 produced both files. Activity laps agreed with the Windows report. Dated sleep, HRV and running VO₂ max were available.
- **Repeat-write fault** — the 14:42 attempt stopped. The original generic error hid the failing check. At 14:44 diagnostics showed mismatches on both versions. Revision histories showed no later content edit. Drive can advance a version for invisible changes. The owner ran a one-time repair pinned to the verified original file contents. At 14:47 the same two private files updated successfully with no duplicate run. The precise cause of the version changes was not independently observed.
- **Trigger** — the owner installed one time-based trigger. The screenshot showed no last run yet. See the verification record below.

## Verification record

**27 December 2026, 15:35 check — both updated.** The report generation time and both file modification times advanced after the manual refresh. Both original files remained private, with no duplicates. This is consistent with automatic collection. Timestamps alone cannot confirm the trigger. Check Apps Script → Executions for a successful time-driven `runCloud` entry.

## What to give Claude

Use the private RunSync4-Maintainer.zip from the owner's saved files. It contains the working source snapshot, manifest and a synthetic test harness. The owner-specific one-time repair is intentionally excluded. The live Apps Script editor may have that extra function appended. Compare the live editor against the snapshot before making changes. No repository push deploys the script. This document is the public handover. The original athlete management prototype notes are in the separate MSS app PR 219. The personal integration is separate from the athlete app.

Run `node test.cjs` in the extracted folder with Node 24. No package installation or real credentials required. It creates Synthetic.html locally. Tests cover deduplication, access and billing gates, date boundaries, provider errors, FIT parsing, private file guards, locks, trigger setup, diagnostic output and changed file versions. Synthetic tests cannot establish account permissions, billing or timer reliability.

### Code map

- `Code.gs` is the combined Apps Script source. `summary` normalises data. `fitLaps_` reads up to 32 laps. `request_` and `poll_` handle Garmin requests. `guard_`, `boardGuard_`, `revisionOK_` and `rememberWrite_` protect destinations. `archive_` stores a rolling history and `renderBoard_` builds an offline HTML document. The embedded PLAN4 and HTML are snapshots. Changing the calendar or the repo viewer will not update those automatically.
- `appsscript.json` selects V8, Australia/Melbourne, Advanced Drive v3, file-specific Drive access, external requests and project trigger management. No web app deployment is required.
- `RunSync4-preview.txt` uses source RunSync4Preview. Check date, generatedLocal, recentHealth, recentActivities, previousCompleteWeeks, coverage and healthComplete. The last flag checks sleep and HRV only. Nulls are unknown. The rolling report includes seven recent dates and five Sunday–Saturday windows. The calendarSnapshot is historical context. approvedGitHubPlan is null.
- `RunSync4-private.html` is a private downloadable dashboard. Each refresh regenerates it. Reopen the latest file to see changes. Earlier offline manual entries are not imported automatically. Archive retention is up to 90 days from use, subject to storage limits. Activity list queries look back 35 days. Data gaps do not imply rest days.
- RunSync 3 uses a separate My Run Plan folder, RunSync-review.txt and optional RunSync-changes.txt. Its 08:30 ChatGPT review and Sunday 10:00 review are separate from the Apps Script timer. Keep adjustment notices independent of wellbeing reports. Never infer a Garmin edit from a recommendation.

## Safe maintenance

- Use a private, single-owner project. Never put credentials, real reports, IDs, owner-specific hashes, logs containing personal details or Windows session files into GitHub. User properties are accessible to code in the project. Review changes before running them. Keep the personal API separate from commercial athlete services. No paid plan or billing changes authorised. Consent and billing flags are owner declarations.
- On an existing installation, run `checkRefresh` for read-only checks. If clear, run `previewRefresh` once and verify both files. Compare timestamps, source, sample counts, known laps and previous file IDs privately. Do not enable another trigger. For an isolated fresh project, the order is checkInstallation, optInPreview after private consent and cost verification, previewRefresh twice, approveTest and enablePolling after explicit approval.
- If stale, check Garmin phone sync, Apps Script Executions, the local time window, authorisation and rate limits. HTTP 429 pauses polling for at least a day. HTTP 401/403 sets a block. Replacing a key alone does not clear it. Investigate before resuming. If either file moved, changed owner or became shared, stop. Never blindly reset file versions, remove checks or replay an uncertain write. A confirmed checksum is preferred to version equality.
- To pause use `stopPolling`. Preserve the existing script before replacing it. Restore the last known working source and manifest if needed. Keep the Windows fallback. `forgetPreview` clears user properties including history and credentials. Reserve it for deliberate removal. Revoke the key separately with Garmin.

## Next work

1. Confirm unattended execution and continued updates on a later day. A fresh report can still have stale or absent overnight metrics.
2. Check daily summary response shape using field names only. Resting heart rate and Body Battery were missing in the first trial. Readiness and recovery are explicitly null in this implementation. Verify provider support and units before adding either.
3. Bring in a validated current plan including rescheduled sessions. Make the archive and dashboard distinguish football, measured runs and missing coverage. Review pacing alerts using rep times.
4. With owner approval, teach the scheduled reviews to verify the new private file identity and source, prefer fresh cloud observations, avoid double counting Windows data and retain verified Windows edit notices. Test stale, missing and duplicate reports before switching.
5. Keep workout publication on Windows until a separate authorised no-cost write path is established. Avoid dual writers.

[Garmin personal use](https://developer.garmin.com/gc-developer-program/personal/personal-faq/) · [Google triggers](https://developers.google.com/apps-script/guides/triggers/installable) · [Drive version semantics](https://developers.google.com/workspace/drive/api/reference/rest/v3/files)
