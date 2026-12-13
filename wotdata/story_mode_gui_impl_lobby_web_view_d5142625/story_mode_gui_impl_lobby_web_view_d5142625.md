# story_mode.gui.impl.lobby.web_view runtime API

- Module: story_mode.gui.impl.lobby.web_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:35Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### story_mode.gui.impl.lobby.web_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LogWindows", 
    "StoryModeWebViewTransparent", 
    "WebViewTransparent", 
    "WindowLogger", 
    "absolute_import", 
    "typing"
  ]
}

### story_mode.gui.impl.lobby.web_view.LogWindows

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_dispose", 
    "_needToBeDisposed", 
    "_populate", 
    "onEscapePress", 
    "setParentWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent._needToBeDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WebViewTransparent.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WebViewTransparent"
}

### story_mode.gui.impl.lobby.web_view.WindowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_isOpened", 
    "logButtonShown", 
    "logClick", 
    "logClose", 
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

### story_mode.gui.impl.lobby.web_view.WindowLogger.logButtonShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WindowLogger"
}

### story_mode.gui.impl.lobby.web_view.WindowLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WindowLogger"
}

### story_mode.gui.impl.lobby.web_view.WindowLogger.logClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WindowLogger"
}

### story_mode.gui.impl.lobby.web_view.WindowLogger.logOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.impl.lobby.web_view.WindowLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.impl.lobby.web_view.LogWindows — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.web_view.LogWindows — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent._dispose (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent._populate (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.StoryModeWebViewTransparent — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WebViewTransparent._dispose (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WebViewTransparent._needToBeDisposed (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WebViewTransparent._populate (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WebViewTransparent.onEscapePress (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WebViewTransparent.setParentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WebViewTransparent — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- story_mode.gui.impl.lobby.web_view.WindowLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WindowLogger.logButtonShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WindowLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WindowLogger.logClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WindowLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WindowLogger.logClose (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WindowLogger — DECLARES_METHOD → story_mode.gui.impl.lobby.web_view.WindowLogger.logOpen (Runtime class dictionary)
- story_mode.gui.impl.lobby.web_view.WindowLogger — INHERITS → story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.web_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:35Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 17 relationships.
