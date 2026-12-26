# Contributing to EKGF Website

## Commit Message Guidelines

This project enforces
[Angular Conventional Commits](https://github.com/angular/angular/blob/main/CONTRIBUTING.md#commit)
using Cocogitto (`cog check`) in CI.

### Commit Message Format

```
<type>(<scope>): <subject>
<BLANK LINE>
<body>
<BLANK LINE>
<footer>
```

- **type** and **subject** are mandatory
- **scope** is optional but recommended
- **body** and **footer** are optional

### Allowed Types (Angular Style)

- **build**: Changes that affect the build system or external
  dependencies (example scopes: grapharch, pages)
- **ci**: Changes to CI configuration files and scripts (example
  scopes: github, pages)
- **docs**: Documentation only changes
- **feat**: A new feature
- **fix**: A bug fix
- **perf**: A code change that improves performance
- **refactor**: A code change that neither fixes a bug nor adds a
  feature
- **test**: Adding missing tests or correcting existing tests
- **style**: Changes that do not affect the meaning of the code
  (white-space, formatting, missing semi-colons, etc)
- **chore**: Other changes that don't modify src or test files (e.g.,
  updating .gitignore)
- **revert**: Reverts a previous commit

### Subject Line Rules (Angular Style)

1. Use imperative, present tense: "change" not "changed" nor "changes"
2. Don't capitalize the first letter
3. No period (.) at the end
4. Maximum 100 characters
5. Should complete the sentence: "If applied, this commit will _your
   subject line here_"

### Examples

```bash
# Good examples
feat: add user authentication
feat(auth): implement JWT token validation
fix(navigation): resolve menu toggle bug on mobile
docs(readme): update installation instructions
refactor(api): simplify error handling logic
perf(images): lazy load hero section images
build(deps): bump the actions/checkout version
ci(github): add conventional commits check to PR workflow

# With scope
feat(homepage): add hero section component
fix(button): correct disabled state styling

# With body
feat(auth): implement JWT token validation

Add middleware to validate JWT tokens on protected routes.
Includes refresh token logic for expired sessions.

# With footer (breaking change)
feat(api): redesign authentication API

BREAKING CHANGE: The authentication endpoints have been redesigned.
Please update client code to use the new /auth/v2 endpoints.
```

### Scope Guidelines

The scope should be the name of the affected area/module. Examples:

- **website**: Site content and publication definition
- **deps**: Dependencies
- **config**: Configuration files
### Validating commit messages

CI runs `cog check` over the commits of every pull request. Locally:

```bash
cog check origin/main..HEAD
```

## Testing Your Changes

```bash
# Build the apex preview and check it
gmake apex-preview
python3 -I scripts/test_apex_preview.py output/apex/site

# Check the repository Pages caller
python3 -I scripts/test_grapharch_pages.py
```

### References

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Cocogitto](https://docs.cocogitto.io/)
- [GraphArch](https://github.com/EKGF/grapharch)
