# Guest launch and dark mode

Use the existing [single-checkout workflow](../../parallel-work.md). Both options leave the learner's normal history under their control.

- [x] Add `uv run app --guest` for one temporary server session. Keep guest work through navigation and remove it after Ctrl+C. Reject combining it with a named database. Verify isolation across two launches in [shutdown tests](../../../tests/test_shutdown.py).
- [x] Follow the system colour scheme until the learner selects one. Keep that choice in the browser across pages and sessions, independently of the learner database. Render the selected theme before the first page paint.
- [x] Put one accessible switch in the main and practice headers. Move the sun along a short track, retract its rays and slide in the crescent cutout. Keep the thumb under the pointer while dragging. Use a short ease-out on release, avoid layout updates and honour reduced motion. Verify keyboard input, click, drag, preference changes, rerendering and draft retention in [theme tests](../../../tests/test_theme.py).
- [x] Check the palette and contrast in both modes on phone and desktop, including equations, plots, inputs and overlays. Get independent review. Use the [integration checks](../../parallel-work.md) for release validation and the suite.
