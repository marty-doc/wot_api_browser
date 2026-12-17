# gui.shared runtime API

- Module: gui.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:34Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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
  "attribute_count": 7, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.EventBus._EventBus__verifyAsyncProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.EventBus.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.EventBus.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.EventBus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.EventBus.handleEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.EventBus.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.EventBus.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.EventBus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_bus.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:44:34Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 44 relationships.
