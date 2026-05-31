---
name: lint-design-ui
description: Lints the UI context and requirement folder to identify documentation aspects that have not followed the established rules. Provides recommendations for corrections. Trigger this skill whenever the user asks to lint, validate, check, or audit the UI requirements or design documentation.
---

# UI Design Linter

This skill guides the agent in reviewing the UI requirements documentation within the `context/requirements/ui/` folder against the established documentation rules.

## 1. Load the Rules

**CRITICAL INSTRUCTION**: Before beginning the linting process, you MUST read the complete set of rules and formatting guidelines located in `../define-ui/rules.md`. These rules are the source of truth for how the documentation must be structured.

## 2. Linting Process

Once you have read the rules:

1. **Scan the Directory**: Explore the `context/requirements/ui/` folder recursively to understand the current structure.
2. **Evaluate Folder Architecture**: Verify that route-level specifications are modularized and co-located. Look for `index.md`, `sections/`, `components/`, and `states.md` within page directories. Check if shared components are properly placed in the `common/` folder.
3. **Evaluate File Formatting**: Read the markdown files and verify they adhere to the templates defined in `rules.md`. Ensure that `index.md` files act as root indices with proper relative links and that no dead links exist. Ensure Glossary (`context.md`) contains no implementation details.
4. **Identify Deviations**: Document any instance where a file, link, or folder structure violates the established rules.

## 3. Reporting Recommendations

Output a linting report to the user summarizing your findings. The report should:
- List each file or directory that violates the rules.
- Clearly explain *why* it violates the rules (referencing the specific rule).
- Provide a concrete, actionable recommendation on how to fix it (e.g., "Extract the sidebar description into `sections/sidebar.md` and link to it from `index.md`").

Offer to automatically apply these corrections for the user if they approve.
