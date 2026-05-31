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

## 3. Documentation & Output Format

### Lazy File Creation
Create files lazily — only when you have resolved content to write.
- If no `context.md` exists, create it only when the first glossary term is resolved.
  - If no `context`,`requirements`, or `ui` `pages` or `routes` exist, create it only when page requirements are established.
- If no ADR directory exists, create it when the first ADR is needed.

### Inline Updates
- Update documentation immediately when a term or requirement is resolved. **Do not batch these updates** at the end of the session. Capture them as they happen.

### File Formats & Templates

#### A. Glossary (`context.md`)
- This file must be **totally devoid of implementation details**.
- It is a glossary and nothing else. Do not treat it as a spec or scratch pad.
- **Template Format**: If `CONTEXT_FORMAT.md` exists in the repository, follow its layout. Otherwise, use the standard format below:
  ```markdown
  # Glossary

  ## Term A
  Definition of Term A.

  ## Term B
  Definition of Term B.
  ```

#### B. UI Sitemap/Index (`context/requirements/ui/index.md`)
Acts as the central wiki index for all UI routes.
**No Dead Links Rule**: Do not create markdown links to pages/routes that have not yet been specified/created. If a page is planned but not yet defined, list it without a link and mark it as `(Planned)`.

```markdown
# UI Requirements Index

## Routes
- [/login](pages/login/index.md) - Authentication screen
- [/dashboard](pages/dashboard/index.md) - Primary application dashboard
- /watch/:videoId (Planned) - Video player and detail screen
```

#### C. UI Specifications Folder Layout & Modularization
Instead of a single giant page-level markdown file, route-level specifications must be modularized and linked in a wiki style.

##### Folder Architecture
- **Page-Specific Files**: All sections, components, and states specific to a particular page/route must be co-located inside that page's directory:
  - `context/requirements/ui/pages/<route>/index.md` (Page entrypoint index)
  - `context/requirements/ui/pages/<route>/sections/<section-name>.md` (Page-specific sections/panels)
  - `context/requirements/ui/pages/<route>/components/<component-name>.md` (Page-specific components)
  - `context/requirements/ui/pages/<route>/states.md` (Page-specific states)
- **Common / Reusable Components**: If a component or section is shared or reused across multiple pages (e.g., a global AppBar, shared navigation elements), it must be placed in a `common` folder sibling to the `pages` folder:
  - `context/requirements/ui/common/<component-name>.md`

All pages referencing a common component must link to it using a relative path (e.g. `[AppBar](../../common/appbar.md)`).

##### 1. Page Root Index (`index.md`)
This file is the entrance point for the route, defining its overview, high-level layout, and providing relative markdown links to all modular sections, components, and states:
```markdown
# Route: `/route` (Page Name)

## Overview
Purpose of this screen.

## High-Level Layout
Description of the overall visual hierarchy, responsive layout grid (e.g. split-pane sidebar on desktop, single column on mobile, bottom tab navigation).

## Sections
- [Section A Name](sections/section_a.md) - Brief description of Section A.
- [Section B Name](sections/section_b.md) - Brief description of Section B.

## Page-Level Components
- [Component X Name](components/component_x.md) - Brief description of Component X.

## Page States & Error Handling
- [Page States](states.md) - Specifications for loading, empty, and error states.
```

##### 2. Page Section (`sections/<section-name>.md`)
Use this format for distinct layouts/panels on a page (e.g., sidebars, toolbars, grids, headers):
```markdown
# Section: [Section Name] (under `/route`)

## Description
A concise description of the section's purpose and layout position.

## Content & Layout Structure
- Detail of visual elements within this section, their positioning, hierarchy, and styling details.

## Interactive Elements
- **[Element Name]**: Description of user actions (clicks, hover, drag-and-drop), triggers, visual transitions, and routing behavior.
```

##### 3. Component Specification (`components/<component-name>.md`)
Use this format for complex, stateful, or reusable elements (e.g., modals, video cards, multi-state buttons):
```markdown
# Component: [Component Name] (under `/route`)

## Overview
Purpose of this component and how it's used.

## Visual Specifications & States
- **Visual Design**: Description of the component's appearance.
- **Hover/Focus State**:
- **Active/Selected State**:
- **Disabled State**:

## Interactions & Input Validation
- **[Interaction Event]**: Expected behavior when interacted with.
- **Validation Rules**: (e.g. constraints on inputs, characters, formats).
```

##### 4. Page States & Error Handling (`states.md`)
Use this file to define page-wide states:
```markdown
# States: `/route` (Page Name)

## Loading State
- What is displayed when data is loading (e.g. skeletons, spinners, transition animations).

## Empty States
- **[Scenario Name]**: Description of what is displayed when no data exists (e.g. empty feed, no search results), including messaging and call-to-actions.

## Error States
- **[Error Type]**: What happens when network, validation, or server errors occur (e.g. retry buttons, error banners, fallback views).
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
