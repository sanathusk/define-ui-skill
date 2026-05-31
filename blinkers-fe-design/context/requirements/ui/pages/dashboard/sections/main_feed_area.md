# Section: Main Feed Area (under `/dashboard`)

## Description
The primary content container displaying the active Space's video feed or Watch Later items.

## Content & Layout Structure
- **Active Space Header**: Displays the current Space name and a "Manage Channels" edit button.
- **Feed Filter Bar**: Located below the header, allowing users to filter the current feed by keyword.
- **Responsive Feed Grid**:
  - **Tablet & Desktop**: 3-column grid of video cards.
  - **Mobile**: Single-column vertical stack of video cards.

## Interactive Elements
- **Manage Channels Button**: Launches the [Manage Channels Dialog](../components/manage_channels_dialog.md).
- **Feed Filter Input**: Filters the video cards in the grid by matching video titles or channel names as the user types.
- **Video Grid**: Houses individual [Video Cards](../components/video_card.md).
