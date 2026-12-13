# gui.Scaleform.framework.managers.TextManager runtime API

- Module: gui.Scaleform.framework.managers.TextManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:21Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.TextManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LOG_ERROR", 
    "TextIcons", 
    "TextManager", 
    "TextManagerMeta", 
    "_TMS", 
    "absolute_import", 
    "text_styles", 
    "viewitems"
  ]
}

### gui.Scaleform.framework.managers.TextManager.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.managers.TextManager.TextIcons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ALERT_ICON", 
    "ARROW_BUTTON", 
    "CHECKMARK_ICON", 
    "CLOCK_ICON", 
    "CREDITS", 
    "FREE_XP", 
    "GOLD", 
    "HUMANS", 
    "ICONS", 
    "INFO_ICON", 
    "LEVEL_10", 
    "LEVEL_5", 
    "NOT_AVAILABLE", 
    "NO_SEASON", 
    "NUT_ICON", 
    "ORDER_IN_PROGRESS_ICON", 
    "PERCENT_ICON", 
    "PREMIUM_IGR_BIG", 
    "PREMIUM_IGR_SMALL", 
    "SWORDS", 
    "XP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.TextManager.TextManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "getTextStyle"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TextManagerMeta.TextManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.TextManager.TextManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TextManager.TextManager"
}

### gui.Scaleform.framework.managers.TextManager.TextManager.getTextStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TextManager.TextManager"
}

### gui.Scaleform.framework.managers.TextManager.TextManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getTextStyle"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.TextManager.TextManagerMeta.getTextStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.TextManager.TextManagerMeta"
}

### gui.Scaleform.framework.managers.TextManager._TMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ALERT_TEXT", 
    "COUNTER_LABEL_TEXT", 
    "COUNTER_TEXT", 
    "CREDITS_TEXT", 
    "CREDITS_TEXT_BIG", 
    "DEFRES_TEXT", 
    "DISABLED_TEXT", 
    "EPIC_TITLE", 
    "EPIC_TITLE_YELLOW", 
    "ERROR_TEXT", 
    "ERR_CURRENCY_TEXT_BIG", 
    "EXP_TEXT", 
    "GOLD_TEXT", 
    "GOLD_TEXT_BIG", 
    "GRAND_TITLE", 
    "GRAND_TITLE_TK", 
    "GRAND_TITLE_YELLOW", 
    "HERO_TITLE", 
    "HERO_TITLE_TK", 
    "HERO_TITLE_YELLOW", 
    "HIGHLIGHT_TEXT", 
    "HIGH_TITLE", 
    "MAIN_BIG_TEXT", 
    "MAIN_TEXT", 
    "MIDDLE_TITLE", 
    "MISSION_STATUS_AVAILABLE", 
    "MISSION_STATUS_UNAVAILABLE", 
    "NEUTRAL_TEXT", 
    "NEUTRAL_TEXT_BIG", 
    "PLAYER_OFFLINE", 
    "PLAYER_ONLINE", 
    "PREMIUM_VEHICLE_NAME", 
    "PROMO_SUB_TITLE", 
    "PROMO_TITLE", 
    "STANDARD_TEXT", 
    "STATS_TEXT", 
    "STATUS_ATTENTION", 
    "STATUS_CRITICAL_TEXT", 
    "STATUS_INFO_TEXT", 
    "STATUS_WARNING_TEXT", 
    "SUCCESS_TEXT", 
    "SUPER_PROMO_TITLE", 
    "TUTORIAL_TEXT", 
    "VEHICLE_NAME", 
    "VEHICLE_STATUS_CRITICAL_TEXT", 
    "VEHICLE_STATUS_CRITICAL_TEXT_SMALL", 
    "VEHICLE_STATUS_INFO_TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.TextManager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.managers.TextManager.TextIcons — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.TextManager.TextManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.TextManager.TextManagerMeta.getTextStyle (Runtime class dictionary)
- gui.Scaleform.framework.managers.TextManager.TextManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.TextManager.TextManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TextManager.TextManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.TextManager.TextManager — DECLARES_METHOD → gui.Scaleform.framework.managers.TextManager.TextManager.getTextStyle (Runtime class dictionary)
- gui.Scaleform.framework.managers.TextManager.TextManager — INHERITS → gui.Scaleform.framework.entities.abstract.TextManagerMeta.TextManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.TextManager._TMS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.TextManager — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:21Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
