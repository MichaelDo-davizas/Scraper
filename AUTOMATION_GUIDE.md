# Windows Task Scheduler Setup Guide

## Automated Daily Scraping

Follow these steps to automatically run the scrapers every day:

---

## Method 1: Task Scheduler (Recommended)

### Step 1: Open Task Scheduler

1. Press `Win + R`
2. Type: `taskschd.msc`
3. Press Enter

### Step 2: Create Basic Task

1. Click **"Create Basic Task"** in the right panel
2. Name: `AI News Dashboard Scraper`
3. Description: `Daily scraping of AI news from Ben's Bites and AI Rundown`
4. Click **Next**

### Step 3: Set Trigger

1. Select **"Daily"**
2. Click **Next**
3. Set start date: Today
4. Set time: `08:00:00` (or your preferred time)
5. Recur every: `1` days
6. Click **Next**

### Step 4: Set Action

1. Select **"Start a program"**
2. Click **Next**
3. Program/script: Browse to `G:\T.A.S.K AI\Antigravity\Scraper\run_scrapers.bat`
4. Click **Next**

### Step 5: Finish

1. Check **"Open the Properties dialog"**
2. Click **Finish**

### Step 6: Configure Advanced Settings

In the Properties dialog:

**General Tab:**
- ✅ Check "Run whether user is logged on or not"
- ✅ Check "Run with highest privileges"

**Conditions Tab:**
- ✅ Uncheck "Start the task only if the computer is on AC power"
- ✅ Check "Wake the computer to run this task" (optional)

**Settings Tab:**
- ✅ Check "Allow task to be run on demand"
- ✅ Check "Run task as soon as possible after a scheduled start is missed"
- If task fails, restart every: `10 minutes`
- Attempt to restart up to: `3` times

Click **OK** and enter your Windows password if prompted.

---

## Method 2: Python Scheduler (Alternative)

Create a Python script that runs continuously:

### Create `scheduler.py`:

```python
import schedule
import time
from tools.run_all import main

def job():
    print(f"Running scheduled scrape at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    main()

# Schedule daily at 8:00 AM
schedule.every().day.at("08:00").do(job)

print("Scheduler started. Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(60)  # Check every minute
```

### Install dependency:
```bash
pip install schedule
```

### Run continuously:
```bash
python scheduler.py
```

**Note:** This requires keeping the Python script running. Use Task Scheduler instead for reliability.

---

## Verification

### Test the Scheduled Task

1. Right-click the task in Task Scheduler
2. Click **"Run"**
3. Check that `.tmp/filtered_articles.json` is updated
4. Open dashboard to verify new data

### Check Task History

1. Select your task in Task Scheduler
2. Click **"History"** tab (bottom)
3. Look for successful runs (Event ID 200)

---

## Troubleshooting

### Task doesn't run:

1. **Check Python path:**
   - Open Command Prompt
   - Type: `python --version`
   - If error, add Python to PATH

2. **Check batch script:**
   - Double-click `run_scrapers.bat` manually
   - Should run without errors

3. **Check permissions:**
   - Task must run with highest privileges
   - User account must have admin rights

### Task runs but no data:

1. Check error logs: `.tmp/bensbites_error.txt` or `.tmp/airundown_error.txt`
2. Run manually: `python tools/run_all.py`
3. Check internet connection

---

## Recommended Schedule

**Daily at 8:00 AM:**
- Fresh articles every morning
- Catches overnight posts
- Ready for your workday

**Alternative schedules:**
- **Twice daily:** 8:00 AM and 6:00 PM
- **Every 6 hours:** 6:00 AM, 12:00 PM, 6:00 PM, 12:00 AM
- **Custom:** Set to your preferred time

---

## Monitoring

### Email Notifications (Optional)

Add to Task Scheduler:
1. Go to **Actions** tab
2. Add **"Send an e-mail"** action (deprecated in newer Windows)
3. Or use PowerShell script to send email on failure

### Log Files

Check these files for scraper activity:
- `.tmp/bensbites_raw.json` - Ben's Bites data
- `.tmp/airundown_raw.json` - AI Rundown data
- `.tmp/filtered_articles.json` - Final merged data

Each file has a `scraped_at` timestamp showing last update.

---

## Uninstalling

To remove the scheduled task:
1. Open Task Scheduler
2. Find "AI News Dashboard Scraper"
3. Right-click → **Delete**
4. Confirm

---

**That's it!** Your AI News Dashboard will now update automatically every day. 🎉
