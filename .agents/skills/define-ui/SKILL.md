---
name: define-ui
description: Relentlessly interviews the user to map and document every minute detail of the application's UI, routes, and design decisions. Captures results as wiki-style markdown files in `context/requirements/ui/`. Trigger this skill whenever the user asks to design, map, define, or update UI pages, user flows, routes, screens, layout structures, or design requirements.
---

# UI Definition & Requirements Mapping

This skill guides the agent in conducting a relentless, highly structured UI interview with the user. The goal is to walk down each branch of the application's design tree (UI routes and pages), resolve dependencies one-by-one, and record specifications under the `context/requirements/ui/` folder as wiki-style markdown files.

---

## 1. Domain Awareness & Codebase Exploration

Before asking the user any questions, you must explore the codebase and existing documentation to gather domain context:

### Repository Structure & Context Map
Identify if the repository has a single context or multiple contexts:
- **Multi-Context**: Check if a `CONTEXT-MAP.md` exists at the root. If it does, the repository has multiple contexts. Find where each context lives and locate context-specific directories (e.g., `src/<context>/docs/adr/`, `src/<context>/CONTEXT.md`).
- **Single Context**: If no `CONTEXT-MAP.md` is found, assume a single context where:
  - The main glossary is at `context/CONTEXT.md`.
  - UI page requirements are recorded in `context/requirements/ui/pages/<route-name>/index.md`.
  - Architectural Decision Records (ADRs) are under `docs/adr/` or `context/requirements/ui/adr/`.

### Codebase Cross-Reference
- **Explore first**: If a design or functional question can be answered by looking at the codebase (e.g., how routing is configured, what database model is used, existing API schemas), explore the codebase first instead of asking.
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
- **Challenge against glossary/requirements**: When the user uses a term or requirement that conflicts with existing terms/language in `CONTEXT.md` (or context-specific glossaries), call it out immediately:
  > "Your glossary/existing requirement (reference to file) defines '[term]' as X, but you seem to mean Y — which is it?"
- **Sharpen fuzzy language**: When the user uses vague or overloaded terms, propose a precise canonical term (e.g., "You're saying 'account' — do you mean the Customer or the User? Those are different things.").
- **Stress-test with concrete scenarios**: When discussing domain relationships or layouts, invent and present specific scenarios that probe edge cases and force the user to define clear boundaries between concepts.

---

## 3. Documentation & Output Format

### Lazy File Creation
Create files lazily — only when you have resolved content to write.
- If no `CONTEXT.md` exists, create it only when the first glossary term is resolved.
- If no `context/requirements/ui/pages/<route>/index.md` exists, create it only when page requirements are established.
- If no ADR directory exists, create it when the first ADR is needed.

### Inline Updates
- Update documentation immediately when a term or requirement is resolved. **Do not batch these updates** at the end of the session. Capture them as they happen.

### File Formats & Templates

#### A. Glossary (`context/CONTEXT.md`)
- This file must be **totally devoid of implementation details**.
- It is a glossary and nothing else. Do not treat it as a spec or scratch pad.
- **Template Format**: If `CONTEXT-FORMAT.md` exists in the repository, follow its layout. Otherwise, use the standard format below:
  ```markdown
  # Glossary

  ## Term A
  Definition of Term A.

  ## Term B
  Definition of Term B.
  ```

#### B. UI Sitemap/Index (`context/requirements/ui/index.md`)
Acts as the central wiki index for all UI routes:
```markdown
# UI Requirements Index

## Routes
- [/login](pages/login/index.md) - Authentication screen
- [/dashboard](pages/dashboard/index.md) - Primary application dashboard
```

#### C. Page Specification (`context/requirements/ui/pages/<route>/index.md`)
Every route folder must contain an `index.md` specifying details for that route:
```markdown
# Route: `/route` (Page Name)

## Overview
Purpose of this screen.

## Layout & Component Structure
- Visual hierarchy and structural layout.

## Interactive Elements
- **[Element Name]**: Behavior, visual states (active, disabled, loading), and validation rules.

## States
- **Loading state**:
- **Empty state**:
- **Error states**:
```

#### D. Architectural Decision Records (ADRs)
Only offer to create an ADR when all three criteria are true:
1. **Hard to reverse**: The cost of changing your mind later is meaningful.
2. **Surprising without context**: A future reader will wonder "why did they do it this way?".
3. **The result of a real trade-off**: There were genuine alternatives and you picked one for specific reasons.

If any of the three is missing, skip the ADR.
- **Template Format**: If `ADR-FORMAT.md` exists in the repository, follow its layout. Otherwise, use:
  ```markdown
  # ADR [ID]: [Title]

  ## Context
  What is the problem and context?

  ## Decision
  What was decided?

  ## Consequences
  What are the trade-offs, benefits, and drawbacks of this decision?
  ```
