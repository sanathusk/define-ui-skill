# Component: Manage Channels Dialog (under `/dashboard`)

## Overview
A dialog that allows users to add or remove YouTube channels associated with the active Space.

## Visual Specifications & States
- **Backdrop Overlay**: Semi-transparent backdrop to focus attention on the modal.
- **Two Tabbed or Stacked Sections**:
  - **My Subscriptions**: List of the user's logged-in YouTube subscriptions with checkbox controls.
  - **Search Public Channels**: Search input with a query result list containing "Add to Space" buttons.

## Interactions & Input Validation
- **Open Trigger**: Click the "Manage Channels" edit button in the [Main Feed Area](../sections/main_feed_area.md) header or select it from the [Space Navigation Sidebar](../sections/sidebar.md) context menu.
- **Add / Remove Subscription**: Toggling a checkbox updates the Space's channel list.
- **Search & Add**: Typing in "Search Public Channels" queries YouTube public channels and shows matching channels. Clicking "Add to Space" inserts the channel into the current Space configuration.
