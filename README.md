# Tom’s running plan

[RunSync history, architecture and maintainer handover](docs/RUNSYNC.md)

![Training roadmap from the November 2K build to January preseason](roadmap.svg)

[Interactive roadmap](roadmap.html) · [Subscribe to the calendar](https://raw.githubusercontent.com/thildebrand6/Tom-s-Running-Plan/main/calendar.ics)

Download the raw HTML file and open it in your browser. Select a marker for the session target. Calendar dates alone do not confirm completion.

## Personal tracking

Use **Import report** to open one or more local RunSync3 review files. Select a metric to inspect readings or add dated values manually. Use **Save offline copy** to retain your changes. Imports run locally. Keep that copy and all health reports outside this public repository.

RunSync reports have limited date coverage. Import regularly to preserve detailed history. Garmin sport labels may include football. Weekly distance uses only Sunday to Saturday windows. Comparing 400 m sessions also requires considering recovery duration, rep count and terrain.

## Updating the graphic

The calendar is the plan source. For this November 2026 to January 2027 block, run `python3 build-roadmap.py YYYY-MM-DD` on Linux with the snapshot date. Commit the refreshed HTML and SVG with calendar changes. Update the phase boundaries and labels in the renderer and viewer when starting a new block.
