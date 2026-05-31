# Section: Space Navigation Sidebar (under `/dashboard`)

## Description
The vertical navigation bar for managing and switching between Spaces.

## Content & Layout Structure
- **Visibility**: Always visible on tablet and desktop; collapsible drawer toggled by the hamburger icon on mobile.
- **Spaces List**: Vertical list of user-created Spaces. Selecting a Space changes the active context.
- **Active State**: The active Space is highlighted.
- **Space Action Button**: A persistent "+ Create Space" button at the bottom of the list.
- **Space Item Options**: Hovering over a Space name reveals a "three-dot" context menu.

## Interactive Elements
- **Space Switcher**:
  - **Behavior**: Clicking a Space updates the active Space ID, causing the Feed Grid and the Watch Later lists to re-filter immediately.
  - **Visual States**: Default, Hover, and Active (selected).
- **Space Action Button**: Clicking "+ Create Space" launches the [Create Space Modal](../components/create_space_modal.md).
- **Space Item Options (Three-dot Menu)**: Clicking the context menu reveals actions:
  - `Rename Space`: Triggers rename flow.
  - `Manage Channels`: Launches the [Manage Channels Dialog](../components/manage_channels_dialog.md).
  - `Delete Space`: Prompts confirmation dialog to delete the Space.
