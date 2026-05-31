# Component: Video Card (under `/dashboard`)

## Overview
An interactive card component displaying details for a single video.

## Visual Specifications & States
- **Card Layout**: Consists of video thumbnail, duration label overlay, video title, channel name, and upload date.
- **Watch Later Overlay Button**: A quick-action clock icon overlaying the thumbnail.
- **Visual States**:
  - **Default**: standard card design.
  - **Hover**: Shows card highlights; displays the clock icon overlay.
  - **Watch Later Active**: Clock icon is filled/colored.
  - **Watch Later Inactive**: Clock icon is an outline.

## Interactions & Input Validation
- **Click Card**: Navigates the application context to `/watch/:videoId`.
- **Click Watch Later Toggle**: Saves/removes the video to/from the global Watch Later list.
