# Task #1: GitHub Advanced Security Cost Scripting Challenge

## Installation
```
brew install pipenv
```

## Prerequsite
Prepare a Github token.

## Usage

```
pipenv install
pipenv shell
export GH_TOKEN=<TOKEN>
python main.py
```

## Technical decisions
Although this is a relatively simple scripting exercise, there is a bit of data processing work and programming logic.

Python is a good choice because it is simple to write with good maintainability.

Bash script can also do the job. I am more comfortable with Python in this exercise and there is no specify requirement that in favor of using bash script.

---

Depends on the context, there maybe a better programming languages should be used.

For example, if the script is going to be shared to the public, bash scripts maybe better. Commands to be used are pretty common or even pre-installed as I can think of.

On the other hand, asking people to configure a proper Python environment is sometimes tricky (e.g. library dependency conflicts) which they end up have to go a further step to setup a virtual environment.
