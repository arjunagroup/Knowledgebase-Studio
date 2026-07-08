# Contributing to KnowledgeBase Studio

Thank you for contributing.

## Development Workflow

1. Create a feature branch.
2. Implement one logical feature.
3. Ensure the project builds successfully.
4. Run all tests.
5. Update documentation if required.
6. Commit with a descriptive message.
7. Submit a Pull Request.

## Coding Rules

- Python 3.12+
- Type hints required
- pathlib preferred over os.path
- Black formatting
- No circular imports
- One responsibility per module

## Commit Convention

feat:
fix:
refactor:
docs:
test:
build:
chore:

Examples

feat(renderer): add TOC support

fix(parser): preserve front matter order

docs: update architecture guide