# States: `/dashboard` (Dashboard Page)

## Loading State
- Displays skeleton loaders in place of the video cards grid and the spaces list while network requests are active.

## Empty States
- **No Channels in Space (Feeds Tab)**: Shows a placeholder graphic with text: *"This Space is empty. Add channels to start building your feed."* contains a CTA button that launches the [Manage Channels Dialog](components/manage_channels_dialog.md).
- **No Videos in Watch Later (Watch Later Tab)**: Shows: *"No saved videos in this Space. Save videos from your feed to watch them later."*

## Error States
- **Sync Failure**: Displayed when API queries or remote sync fails. Shows an error graphic, descriptive error message (*"Failed to load feed."*), and a **Retry** button.
