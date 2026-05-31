---
name: define-ui
description: Relentlessly interviews the user to map and document every minute detail of the application's UI, routes, and design decisions. Captures results as wiki-style markdown files in `context/requirements/ui/`. Trigger this skill whenever the user asks to design, map, define, or update UI pages, user flows, routes, screens, layout structures, or design requirements.
---

# UI Definition & Requirements Mapping

This skill guides the agent in conducting a relentless, highly structured UI interview with the user. The goal is to walk down each branch of the application's design tree (UI routes and pages), resolve dependencies one-by-one, and record specifications under the `context/requirements/ui/` folder as wiki-style markdown files.

---

## 1. Domain Awareness & Codebase Exploration

Before asking the user any questions, you must explore the context folder and existing documentation to gather domain context:

### Repository Structure
The repository has a single context:
- The main glossary is at `context.md` at the repository root.
- UI page requirements are recorded in `context/requirements/ui/pages/<route-name>/index.md` as the root of a modular tree, with sub-sections, components, and states stored in separate files in the same directory.
- Architectural Decision Records (ADRs) are under `docs/adr/` or `context/requirements/ui/adr/`.


### Codebase Cross-Reference
- **Explore first**: If a design or functional question can be answered by looking at the existing requirements in the context folder (eg: Is the route present in the context folder, what are the compoenents/sections of the page), explore the codebase first instead of asking.
- **Identify contradictions**: Compare the user's stated requirements with the existing code. If the user states a requirement that contradicts how the system is currently coded (e.g., the user says "partial cancellation is possible" but the code only supports cancelling whole orders), call out the contradiction immediately.

---

## 2. Interactive Session Rules

### Walk the Design Tree
- Detail the UI page-by-page and route-by-route.
- Walk down each branch of the design tree, resolving dependencies between decisions one-by-one.
- **Ask questions one at a time.** Wait for feedback on each question before continuing to the next.
- Do not be eager to move to the next question or aspect. Favor capturing all details along one specific path/route before jumping to the next path.

### Recommend Options
- For each question you ask, provide your recommended answer or design approach.
- Explain the rationale for your recommendation to help the user make an informed decision.

### Language & Domain Discipline
- **Challenge against glossary/requirements**: When the user uses a term or requirement that conflicts with existing terms/language in `context.md`, call it out immediately:
  > "Your glossary/existing requirement (reference to file) defines '[term]' as X, but you seem to mean Y — which is it?"
- **Sharpen fuzzy language**: When the user uses vague or overloaded terms, propose a precise canonical term (e.g., "You're saying 'account' — do you mean the Customer or the User? Those are different things.").
- **Stress-test with concrete scenarios**: When discussing domain relationships or layouts, invent and present specific scenarios that probe edge cases and force the user to define clear boundaries between concepts.

---

## 3. Output Format Rules

**CRITICAL INSTRUCTION**: Before creating or modifying any files, you MUST read the complete set of formatting guidelines located in `rules.md` in this skill's directory.

The `rules.md` file contains instructions for:
- How to format output files (glossary, UI sitemap, route-level modularization, components, sections, states, and ADRs).

Do not proceed with documenting the specifications without familiarizing yourself with and strictly adhering to those rules.
