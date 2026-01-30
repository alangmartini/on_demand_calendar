.PHONY: start install clean venv

VENV := venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

# Start the application (creates venv and installs deps if needed)
start: $(VENV)/bin/activate
	$(PYTHON) calendar_hotkey.py

# Create virtual environment
$(VENV)/bin/activate:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

# Install/update dependencies
install: $(VENV)/bin/activate
	$(PIP) install -r requirements.txt

# Remove virtual environment
clean:
	rm -rf $(VENV)

# Reinstall everything from scratch
reinstall: clean start
