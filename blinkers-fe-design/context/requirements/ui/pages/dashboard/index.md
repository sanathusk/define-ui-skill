# Route: `/dashboard` (Dashboard Page)

## Overview
The main hub of Blinkers once authenticated. It allows the user to browse their customized, algorithm-free chronological video feeds and watch later list, organized by Spaces.

## High-Level Layout
The page layout consists of:
- A top AppBar header containing branding, global search, and user profile actions.
- A side panel for Space-based navigation (always visible on desktop, drawer on mobile).
- A bottom navigation bar to switch views on mobile viewports.
- A central feed area hosting the active Space header, filtering input, and responsive video cards grid.

## Sections
- [Top AppBar](../../common/appbar.md) - Global search bar, user profile avatar, mobile menu button.
- [Space Sidebar](sections/sidebar.md) - List of spaces, add space action, space management context menus.
- [Bottom Tab Bar](sections/bottom_tab_bar.md) - Tab selector for Feeds and Watch Later tabs on mobile.
- [Main Feed Area](sections/main_feed_area.md) - Active space header, feed keyword filter bar, and grid.

## Page Components
- [Video Card](components/video_card.md) - Visual card representing an individual video with quick-save watch later action.
- [Create Space Modal](components/create_space_modal.md) - Centered dialog modal to add a new Space.
- [Manage Channels Dialog](components/manage_channels_dialog.md) - Centered dialog modal to subscribe/unsubscribe channels within a Space.

## Page States & Error Handling
- [Page States](states.md) - Specifications for loading skeleton states, empty states (empty spaces/empty watch later), and sync errors.
