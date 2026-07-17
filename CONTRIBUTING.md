# Contributing to Desktop Wallpaper Changer

## Project Status

This is a personal project maintained solely by [PerryLink](https://github.com/PerryLink). It is not actively seeking external contributors at this time. That said, bug reports, suggestions, and pull requests are welcome and will be reviewed when time permits.

---

## Reporting Issues

If you encounter a bug or have a feature request, please [open an issue](https://github.com/PerryLink/desktop-wallpaper-changer/issues) with the following information:

**For bugs:**
- Operating system and version
- Python version (`python --version`)
- Steps to reproduce the problem
- Expected behavior vs. actual behavior
- Any relevant error messages or stack traces

**For feature requests:**
- A clear description of the feature
- The use case or problem it solves

---

## Development Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/PerryLink/desktop-wallpaper-changer.git
   cd desktop-wallpaper-changer
   ```

2. **Install Poetry** (if not already installed)

   ```bash
   pip install poetry
   ```

3. **Install dependencies**

   ```bash
   poetry install
   ```

4. **Run the tool locally**

   ```bash
   poetry run wallpaper change
   ```

5. **Run the test suite**

   ```bash
   poetry run pytest
   ```

---

## Code Style

This project follows [PEP 8](https://peps.python.org/pep-0008/). Code is formatted with [Black](https://black.readthedocs.io/).

Before submitting any changes, please run:

```bash
poetry run black src/ tests/
```

Key conventions:
- Maximum line length: 88 characters (Black default)
- Use descriptive variable and function names
- Keep functions small and focused on a single responsibility

---

## Submitting a Pull Request

1. Fork the repository and create a branch from `main`:

   ```bash
   git checkout -b fix/your-fix-description
   ```

2. Make your changes, following the code style guidelines above.

3. Add or update tests to cover your changes.

4. Ensure all tests pass:

   ```bash
   poetry run pytest
   ```

5. Commit your changes with a clear message:

   ```bash
   git commit -m "fix: describe what was fixed"
   ```

6. Push to your fork and open a Pull Request against the `main` branch.

7. Describe what the PR changes and why in the PR description.

---

## Contact

For questions or direct feedback, reach out via email: novelnexusai@outlook.com
