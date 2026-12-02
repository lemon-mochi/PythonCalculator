# PythonCalculator
Small calculator project developed using Python.
The challenge: For this small project, I will not be using any LLMs or coding agents. Everything line will be written by me. I will debug using `print()` statements like old times.

# Technologies used
I am currently using python's tkinter. This is built-in and does not require any installation. I am using `Python3.14`.

## Setting up virtual Python environment ##
I used `Python3.14` for this project.

Enter the following in the terminal:
```bash
# 1. Create the virtual environment (named 'venv')
python3 -m venv venv

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Install packages from the requirements.txt file
pip install -r requirements.txt
```

## Running the program
```bash
python main.py
```
or
```bash
python3 main.py
```

# Test cases
To run tests,
```
python3 -m pytest
```

# Problems
```
TypeError: can only concatenate str (not "int") to str
```
This happens when the number becomes a float.