# Contributing to s21_string+

Thank you for your interest in contributing! Here's how to get started.

## Getting Started

1. **Fork** the repository and clone your fork locally.
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes.
4. Run the tests and make sure everything passes:
   ```bash
   cd src && make test
   ```
5. Open a **Pull Request** with a clear description of what you changed and why.

## Code Style

This project follows the [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html) adapted for C.

- Use `snake_case` for function and variable names.
- Keep functions small and focused (single responsibility).
- Use the `s21_` prefix for all public API functions.
- Comment non-obvious logic inline; add doc-comments above function definitions.

## Testing Requirements

- All new functions must have unit tests using the [Check](https://libcheck.github.io/check/) framework.
- Tests must cover ≥ 80% of each new function (verified by `make gcov_report`).
- For functions that shadow standard library functions, each test **must** compare `s21_*` output against the standard equivalent.

## Reporting Issues

If you find a bug:
1. Check that it hasn't already been reported in [Issues](../../issues).
2. Open a new issue with:
   - A minimal reproduction case
   - Expected vs actual output
   - Your OS and compiler version

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
