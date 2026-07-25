# Contributing

Thank you for your interest in improving the Healthcare Operations Analytics Dashboard project.
This repository is designed to be easy to explore, extend, and maintain.

## Getting Started

1. Fork the repository and clone your fork.
2. Create a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

3. Install the project dependencies:

```powershell
pip install -r requirements.txt
```

## Common Tasks

- Generate the synthetic dataset:

```powershell
python python/generate_dataset.py
```

- Validate the generated dataset:

```powershell
python python/validation_script.py
```

- Review dataset analytics:

```powershell
python python/analyze_dataset.py
```

- Open the Power BI dashboard:

`powerbi/Healthcare_Analytics_Portfolio.pbix`

## Contribution Guidelines

- Create a new feature branch from `main`.
- Keep changes focused and easy to review.
- Update documentation when adding new features or changing workflows.
- Use clear commit messages and pull request descriptions.

## Reporting Issues

If you find a bug or have an improvement idea, please open an issue with:

- A short description of the problem or improvement
- Steps to reproduce the issue
- Expected behavior and actual behavior

## Project Structure

- `data/` - Raw and cleaned dataset storage
- `python/` - Data generation, validation, and analysis scripts
- `powerbi/` - Power BI dashboard file
- `screenshots/` - Project preview images
- `README.md` - Project overview and instructions
- `requirements.txt` - Python dependencies

Thank you for contributing to the Healthcare Analytics Portfolio project!