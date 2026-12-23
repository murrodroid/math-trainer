---
name: Math Trainer
description: A topic browser, mathematical reference and two focused practice modes for the web.
colors:
  pine: "#136348"
  strong: "#094930"
  on-pine: "#ffffff"
  wash: "#e4efe7"
  hover: "#edf2eb"
  focus: "#a85808"
  warning: "#96480b"
  paper: "#faf9f5"
  surface: "#ffffff"
  ink: "#1c302b"
  prose: "#334e44"
  muted: "#52665e"
  edge: "#d7dfd8"
  dark-pine: "#87dbb2"
  dark-strong: "#a2edc8"
  dark-on-pine: "#0c3025"
  dark-wash: "#203b32"
  dark-hover: "#2b3e38"
  dark-focus: "#ffbf78"
  dark-warning: "#ffb677"
  dark-paper: "#131b1a"
  dark-surface: "#1c2725"
  dark-ink: "#ecf1ea"
  dark-prose: "#d1e0d9"
  dark-muted: "#aabeb5"
  dark-edge: "#344742"
typography:
  display:
    fontFamily: 'Georgia, "Times New Roman", serif'
    fontSize: "clamp(35px, 4vw, 46px)"
    fontWeight: 400
    lineHeight: 1.16
    letterSpacing: "-0.035em"
  prompt:
    fontFamily: 'Georgia, "Times New Roman", serif'
    fontSize: "clamp(23px, 2.25vw, 30px)"
    fontWeight: 400
    lineHeight: 1.48
  body:
    fontFamily: "system-ui, sans-serif"
    fontSize: "17px"
    lineHeight: 1.65
  action:
    fontFamily: "system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.4
rounded:
  action: "9px"
  field-intro: "14px"
  sidebar: "16px"
spacing:
  action-gap: "10px"
  gutter: "22px"
  narrow-gutter: "16px"
components:
  link-primary:
    backgroundColor: "{colors.pine}"
    textColor: "{colors.on-pine}"
    typography: "{typography.action}"
    rounded: "{rounded.action}"
    padding: "12px 18px"
  link-primary-hover:
    backgroundColor: "{colors.strong}"
  link-secondary:
    textColor: "{colors.pine}"
    typography: "{typography.action}"
    rounded: "{rounded.action}"
    padding: "12px 18px"
  link-secondary-hover:
    backgroundColor: "{colors.hover}"
    textColor: "{colors.strong}"
  home-sidebar:
    backgroundColor: "{colors.wash}"
    textColor: "{colors.prose}"
    rounded: "{rounded.sidebar}"
---

# Math Trainer

## Overview

Home starts with a topic. Learn opens a reference, Intuition asks for a judgment and Calculations asks for a result. The same masthead stays visible across these views. The space below it changes from browsing columns to a single reading or working column.

## Colors

Pine marks navigation, actions and selected items. Pair filled actions with on-pine, which becomes dark green when the accent turns mint in dark mode. Use ink for headings, prose for explanations and muted text for supporting notes. Reserve amber for visible focus and warnings. Switch each role to its dark counterpart together.

## Typography

Set titles and questions in regular Georgia. Use the system sans serif for explanations, navigation and controls. Keep equations in native math type with horizontal scrolling for long expressions.

## Layout

- **Home** gives search and topic selection the wider column. A narrower panel holds ways to resume, review or try a modelling decision. Stack it below the topic at 780px and narrower.
- **Learn** pairs a sticky field list with expandable subjects and lesson links. At 740px and narrower a selector replaces the list. A lesson can widen for an interactive figure before returning to the reading column.
- **Practice** puts a topic selector beside the heading, then a single question between fine rules. Stack the selector below the heading at 780px and narrower.

Center the browser within 1090px and lesson text within 720px. Use narrow gutters at 690px and below.

## Elevation & Depth

Keep the page flat. Separate rows with fine rules (1px) and group related material with a pale wash. The theme switch uses a small shadow beneath its movable thumb.

## Shapes

Use gently rounded corners for actions and broader curves for the field introduction and Home sidebar. Leave subject rows and question text open at the sides.

## Components

- **Navigation** keeps Home, Learn, Intuition and Calculations in order. Pine text and an underline (3px) mark the current tab and hover. Move the links onto a second row at 950px and narrower.
- **Study actions** pair a filled primary link with outlined alternatives. Keep a minimum height of 46px and show a contrasting focus outline (3px) with space around it (3px).
- **Learn panel** opens on request beside the question on screens at least 1000px wide and 600px tall. Elsewhere it opens inline with its own scrolling area (up to 62dvh). Escape closes it and restores focus. Keep the answer and scratchpad intact.
- **Theme switch** slides a circular thumb between sun and moon. Support click, drag and keyboard input. Respect reduced motion and remember the choice in the browser.

## Do's and Don'ts

- **Do** lead a lesson with intuition, link to the rule and worked reasoning, and offer practice at the end.
- **Do** let learners work on paper and compare their reasoning or check a number without typing a draft.
- **Don't** expose a method through a title, reference or control before the learner chooses it or requests help in a [method-selection task](docs/learning-design.md).
