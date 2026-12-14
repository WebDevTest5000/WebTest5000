Browser.py - Quick Playwright Browser Automation Script

What's this?
Just a straightforward Python script using Playwright to automate clicking through a couple of pages in Chrome/Chromium. Instead of running hidden in the background, it pops open a real browser window so you can actually watch everything happen on screen.

What it does:
- Opens up a visible Chromium browser window and a fresh tab.
- Loads Google and clicks the "Gmail" link.
- Grabs the third "Create an account" text element it finds on the page (.nth(2)) and clicks it.
- Checks whether that button is visible and enabled, runs a quick visibility check, and prints out its status along with how many matching elements are on the page.
- Keeps the browser window open in a loop at the end so it doesn't just vanish the second it finishes—handy when you want to look around the page or inspect elements afterward.

What you'll need:
- Python 3
- Playwright (`pip install playwright`)
- Chromium installed via Playwright (`playwright install chromium`)

(Note: `pytest` is imported at the top, though right now this just runs directly as a regular Python script rather than through pytest.)

How to run it:
Open your terminal in the project folder and run:

    python Browser.py

Since it stays open at the end, just hit `Ctrl + C` in your terminal whenever you're done and want to close it.