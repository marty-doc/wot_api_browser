# gui.shared runtime API

- Module: gui.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:58Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventBus", 
    "EventPriority", 
    "RemoteDataDownloader", 
    "SoundEffectsId", 
    "absolute_import", 
    "account_settings_helper", 
    "actions", 
    "badges", 
    "close_confiramtor_helper", 
    "compat_vehicles_cache", 
    "crits_mask_parser", 
    "denunciator", 
    "economics", 
    "event_bus", 
    "event_dispatcher", 
    "events", 
    "formatters", 
    "g_eventBus", 
    "getSharedServices", 
    "gui_items", 
    "image_helper", 
    "items_cache", 
    "items_parameters", 
    "lock_overlays", 
    "missions", 
    "money", 
    "notifications", 
    "personality", 
    "rq_cooldown", 
    "skill_parameters", 
    "sort_key", 
    "sound_helpers", 
    "system_factory", 
    "tooltips", 
    "tutorial_helper", 
    "utils", 
    "vehicle_stats_helper", 
    "view_helpers"
  ]
}

### gui.shared.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.EventBus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.EventBus._EventBus__verify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus._EventBus__verifyAsyncProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.handleEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventBus.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus"
}

### gui.shared.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.getSharedServices

- Kind: function
- Signature: (manager)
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

- gui.shared.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus._EventBus__verify (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.addListener (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.addRestriction (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.clear (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.handleEvent (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.removeListener (Runtime class dictionary)
- gui.shared.EventBus — DECLARES_METHOD → gui.shared.EventBus.removeRestriction (Runtime class dictionary)
- gui.shared.EventBus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared — IMPORTS → gui.shared.RemoteDataDownloader (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.SoundEffectsId (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.account_settings_helper (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.actions (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.badges (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.close_confiramtor_helper (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.compat_vehicles_cache (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.crits_mask_parser (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.denunciator (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.economics (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.event_bus (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.formatters (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.gui_items (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.image_helper (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.items_cache (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.items_parameters (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.lock_overlays (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.missions (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.money (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.notifications (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.personality (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.rq_cooldown (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.skill_parameters (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.sort_key (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.sound_helpers (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.system_factory (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.tooltips (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.tutorial_helper (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.utils (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.vehicle_stats_helper (Runtime module namespace reference)
- gui.shared — IMPORTS → gui.shared.view_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:58Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 44 relationships.
