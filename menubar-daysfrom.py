#!/usr/bin/env python3
"""
Menu bar timer showing days since date
"""

import rumps
from datetime import datetime, timezone
from pathlib import Path
import sys
import os

SCRIPT_DIR = Path(__file__).parent.resolve()
ICON_PATH = SCRIPT_DIR / "hourglass_icon.png"


class StartDateTimer(rumps.App):
    def __init__(self):
        icon = str(ICON_PATH) if ICON_PATH.exists() else None
        super(StartDateTimer, self).__init__("", icon=icon)
        self.start_date = datetime(2025, 4, 18, tzinfo=timezone.utc)
        self.display_mode = "days"  # Track which unit to display (days, weeks, months, hours)
        self.update_timer()
        
    def update_timer(self):
        """Update the menu bar title and menu items"""
        now = datetime.now(timezone.utc)
        delta = now - self.start_date

        days = delta.days
        weeks = days // 7
        months = days // 30  # Approximate
        hours = delta.total_seconds() / 3600

        # Update menu bar title based on display mode
        if self.display_mode == "days":
            self.title = f"{days} D"
        elif self.display_mode == "weeks":
            self.title = f"{weeks} W"
        elif self.display_mode == "months":
            self.title = f"{months} M"
        elif self.display_mode == "hours":
            self.title = f"{int(hours)} H"

        # Clear and rebuild menu
        self.menu.clear()
        self.menu.add(rumps.MenuItem(f"Days: {days}", callback=self.set_display_days))
        self.menu.add(rumps.MenuItem(f"Weeks: {weeks}", callback=self.set_display_weeks))
        self.menu.add(rumps.MenuItem(f"Months: {months}", callback=self.set_display_months))
        self.menu.add(rumps.separator)
        self.menu.add(rumps.MenuItem(f"Hours: {int(hours)}", callback=self.set_display_hours))
        self.menu.add(rumps.separator)
        start_date_str = self.start_date.strftime("%B %d, %Y")
        self.menu.add(rumps.MenuItem(f"Since: {start_date_str}", callback=None))
        self.menu.add(rumps.separator)
        self.menu.add(rumps.MenuItem("Change Start Date...", callback=self.change_start_date))
        self.menu.add(rumps.separator)
        self.menu.add(rumps.MenuItem("Restart", callback=self.restart_app))
        self.menu.add(rumps.MenuItem("Quit", callback=rumps.quit_application))
    
    @rumps.timer(60)  # Update every 60 seconds
    def timer_update(self, _):
        """Periodic update callback"""
        self.update_timer()

    def change_start_date(self, _):
        """Allow user to change the start date"""
        window = rumps.Window(
            message="Enter new start date (YYYY-MM-DD):",
            title="Change Start Date",
            default_text=self.start_date.strftime("%Y-%m-%d"),
            ok="Set Date",
            cancel="Cancel",
            dimensions=(200, 20)
        )
        response = window.run()

        if response.clicked:
            try:
                # Parse the new date
                date_str = response.text.strip()
                new_date = datetime.strptime(date_str, "%Y-%m-%d")
                self.start_date = new_date.replace(tzinfo=timezone.utc)

                # Update the display immediately
                self.update_timer()

                rumps.notification(
                    title="Start Date Updated",
                    subtitle="",
                    message=f"New start date: {date_str}"
                )
            except ValueError:
                rumps.alert(
                    title="Invalid Date",
                    message="Please enter date in YYYY-MM-DD format (e.g., 2025-04-18)"
                )

    def restart_app(self, _):
        """Restart the application"""
        python = sys.executable
        os.execl(python, python, *sys.argv)

    def set_display_days(self, _):
        """Set display mode to days"""
        self.display_mode = "days"
        self.update_timer()

    def set_display_weeks(self, _):
        """Set display mode to weeks"""
        self.display_mode = "weeks"
        self.update_timer()

    def set_display_months(self, _):
        """Set display mode to months"""
        self.display_mode = "months"
        self.update_timer()

    def set_display_hours(self, _):
        """Set display mode to hours"""
        self.display_mode = "hours"
        self.update_timer()


if __name__ == "__main__":
    app = StartDateTimer()
    app.run()
