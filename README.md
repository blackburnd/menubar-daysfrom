# Days From - macOS Menu Bar Timer

A simple macOS menu bar app that displays the time elapsed since a specified start date. Perfect for tracking project durations, sobriety milestones, or any other time-based goals.

## Features

- **Hourglass icon** with customizable display in menu bar
- **Multiple time units**: Switch between Days, Weeks, Months, or Hours
- **Interactive menu**: Click any time unit to display it in the menu bar
- **Customizable start date**: Change the start date at any time
- **Auto-updates**: Refreshes every 60 seconds
- **Dark mode compatible**: Icon adapts for visibility

## Installation

### Prerequisites
- macOS
- Python 3.9 or higher

### Setup

1. Clone or download this repository
2. Navigate to the project directory:
```bash
cd menubar-daysfrom
```

3. Create a virtual environment and install dependencies:
```bash
python3 -m venv venv
./venv/bin/pip3 install -r requirements.txt
```

4. Start the app:
```bash
./bin/start-daysfrom.sh
```

## Usage

### Menu Bar Display
The app shows an hourglass icon followed by the time value (e.g., "254 D")

### Interactive Menu
Click the menu bar item to access:
- **Days/Weeks/Months/Hours**: Click any of these to switch the menu bar display
- **Since**: Shows your current start date
- **Change Start Date**: Opens a dialog to set a new start date (format: YYYY-MM-DD)
- **Restart**: Restart the application
- **Quit**: Close the application

### Management Commands

**Start the app:**
```bash
./bin/start-daysfrom.sh
```

**Stop the app:**
```bash
./bin/stop-daysfrom.sh
```

### Auto-Start on Login

To have the app automatically start when you log in to macOS:

#### Option 1: LaunchAgent (Recommended)

The easiest and most reliable method using macOS LaunchAgent:

```bash
# Install auto-start
./bin/install-launch-agent.sh

# To remove auto-start
./bin/uninstall-launch-agent.sh
```

This will:
- Create a LaunchAgent that starts the app on login
- Start the app immediately
- Ensure the app runs every time you log in

#### Option 2: macOS Login Items

1. Run the launcher creator:
```bash
./bin/create-launcher.sh
```

2. Add to Login Items:
   - Open **System Settings**  **General**  **Login Items**
   - Click the **+** button under "Open at Login"
   - Navigate to `~/Applications/DaysFrom.app`
   - Click "Open"

#### Option 3: Manual Automator App

1. Create a launcher app using Automator:
   - Open **Automator**
   - Choose **Application**
   - Add **Run Shell Script** action
   - Paste the full path to `start-daysfrom.sh`
   - Save as "DaysFrom Launcher" in Applications folder

2. Add to Login Items as described in Option 2

**Note**: Without auto-start setup, you'll need to manually run `./bin/start-daysfrom.sh` after each restart.

## Configuration

The default start date is April 18, 2025. You can change this either:
- Through the menu: Click "Change Start Date..."
- Or edit `menubar-daysfrom.py` and modify line 20:
```python
self.start_date = datetime(2025, 4, 18, tzinfo=timezone.utc)
```

Update frequency can be changed by editing line 52:
```python
@rumps.timer(60)  # Change 60 to desired seconds
```

## Troubleshooting

If the app doesn't appear in your menu bar:
1. Check if it's running: `ps aux | grep daysfrom`
2. Check error logs: `cat /tmp/daysfrom.out`
3. Restart: `./bin/stop-daysfrom.sh && ./bin/start-daysfrom.sh`

## License

This project is open source and available for personal and commercial use.

## Development

### Running Tests

```bash
# Install development dependencies
./venv/bin/pip3 install -r requirements-dev.txt

# Run tests
./venv/bin/python3 -m pytest tests/ -v

# Run tests with coverage
./venv/bin/python3 -m pytest tests/ -v --cov=daysfrom_core --cov-report=term-missing
```

## Requirements

- rumps >= 0.4.0
- pyobjc-framework-Cocoa >= 11.1
