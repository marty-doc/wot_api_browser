# holiday_ops.gui.shared.events runtime API

- Module: holiday_ops.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:11Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### holiday_ops.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CelebrityAnimationEvent", 
    "CelebrityStoriesEvent", 
    "GladeVisibilityEvent", 
    "HasCtxEvent", 
    "HolidayOpsEvent", 
    "InitialNotificationEvent", 
    "LevelUpAnimation", 
    "MarketPlaceRewardEvent", 
    "ObjectHoverEvent", 
    "ResourcesConverterPopup", 
    "ResourcesEvent", 
    "SackOwnerEvent", 
    "SharedEvent", 
    "absolute_import"
  ]
}

### holiday_ops.gui.shared.events.CelebrityAnimationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANIMATION_VIEW_CLOSED", 
    "CLOSE_ANIMATION_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.CelebrityStoriesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STORIES_VIEW_CLOSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.GladeVisibilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "END_FADE_IN", 
    "END_FADE_OUT", 
    "GLADE_FINALIZE", 
    "START_FADE_IN", 
    "START_FADE_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.shared.events.HolidayOpsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SWITCH_HOLIDAY_OPS_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.InitialNotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INITIAL_NOTIFICATION_SHOWN"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.shared.events.LevelUpAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGED_VIEW", 
    "END", 
    "START"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.MarketPlaceRewardEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ON_VEHICLE_APPEARANCE_RESET"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.ObjectHoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.ResourcesConverterPopup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIDE", 
    "SHOW"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.shared.events.ResourcesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.shared.events.SackOwnerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "END_PURCHASE", 
    "SACK_OWNER_PAGE_VISITED", 
    "START_PURCHASE", 
    "TO_HANGAR"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.shared.events.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.shared.events.CelebrityAnimationEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.CelebrityStoriesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.GladeVisibilityEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.HolidayOpsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.InitialNotificationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.LevelUpAnimation — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.MarketPlaceRewardEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ObjectHoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ResourcesConverterPopup — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ResourcesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.SackOwnerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:11Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
