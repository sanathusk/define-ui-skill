# Component: Create Space Modal (under `/dashboard`)

## Overview
A dialog that prompts the user to enter a name to create a new Space.

## Visual Specifications & States
- Centered modal dialog with a semi-transparent backdrop overlay.
- Text Input field for the Space Name.
- Actions: "Create" (Primary button) and "Cancel" (Secondary button).

## Interactions & Input Validation
- **Open Trigger**: Click "+ Create Space" in the [Space Navigation Sidebar](../sections/sidebar.md).
- **Validation Rules**:
  - Name must not be empty.
  - Name must be unique (not matching any existing Space name).
- **Actions**:
  - **Create**: Validates inputs, saves the Space, sets it as active, and closes the modal.
  - **Cancel**: Closes the modal immediately without any side effects.
