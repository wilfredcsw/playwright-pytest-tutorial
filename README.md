PWMS Playwright Initial Setup:

1. Install required software
	- Git
	- Python 3.13 or latest stable Python 3
	- VS Code
	- Google Chrome / Microsoft Edge

2. Clone GitHub repo
	- go to folder
	- run "git clone https://github.com/wilfredcsw/playwright-pytest-tutorial.git"
	- cd playwright_pytest_tutorial

3. Create virtual environment
	- open vscode
	- run in powershell "python -m venv .venv"
	- activate ".\.venv\Scripts\Activate.ps1"
	- you should see "(.venv)" in terminal

4. Install dependencies
	- run "pip install playwright pytest pytest-playwright python-dotenv"
	- install playwright browsers "python -m playwright install"

5. Create .env file in project root
	- add in .env:
		APP_USERNAME=your_username_here
		APP_PASSWORD=your_password_here
		APP_URL=http://your-app-url/login

6. Check .gitingnore
	- make sure .gitignore contains:
		.venv/
		__pycache__/
		*.pyc
		.vscode/
		.env
		.pytest_cache/

7. Check project structure
	playwright_pytest_tutorial/
	├── tests/
	├── utils/
	├── .env
	├── .env.example
	├── .gitignore
	├── pytest.ini

8. Run test
	- run "python -m pytest tests/test_receiving_operation.py -v --headed -s"

Additional Notes:
	- Make sure to activate env if not activated before running the test.

	- using verbose "-v" for easier debugging
		- test file
		- test name
		- browser
		- result

	- using "--headed"
		- Open browser UI
		- without --headed browser will not be visible

	- using "-s"
		- show print() output
