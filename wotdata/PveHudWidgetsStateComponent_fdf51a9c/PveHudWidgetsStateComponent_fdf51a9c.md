# PveHudWidgetsStateComponent runtime API

- Module: PveHudWidgetsStateComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:26Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### PveHudWidgetsStateComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "HasCtxEvent", 
    "PveHudWidgetHasCtxEvent", 
    "PveHudWidgetsStateComponent", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "g_eventBus", 
    "getPveHudLogger", 
    "typing"
  ]
}

### PveHudWidgetsStateComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### PveHudWidgetsStateComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveHudWidgetsStateComponent.DynamicScriptComponent"
}

### PveHudWidgetsStateComponent.EVENT_BUS_SCOPE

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

### PveHudWidgetsStateComponent.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### PveHudWidgetsStateComponent.PveHudWidgetHasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_STATE", 
    "INIT_STATE", 
    "RESTORE_STATE", 
    "UPDATE_STATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendEvent", 
    "changeState", 
    "initState", 
    "updateState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._sendEvent

- Kind: method
- Signature: (eventType, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.changeState

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.initState

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

### PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.updateState

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveHudWidgetsStateComponent.PveHudWidgetsStateComponent"
}

### PveHudWidgetsStateComponent.WidgetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### PveHudWidgetsStateComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### PveHudWidgetsStateComponent.getPveHudLogger

- Kind: function
- Signature: ()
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

- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_PROPERTY → PveHudWidgetsStateComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_PROPERTY → PveHudWidgetsStateComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_PROPERTY → PveHudWidgetsStateComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent — DECLARES_PROPERTY → PveHudWidgetsStateComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PveHudWidgetsStateComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PveHudWidgetsStateComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- PveHudWidgetsStateComponent.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- PveHudWidgetsStateComponent.PveHudWidgetHasCtxEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._onAvatarReady (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.PveHudWidgetsStateComponent._sendEvent (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.changeState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.initState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — DECLARES_METHOD → PveHudWidgetsStateComponent.PveHudWidgetsStateComponent.updateState (Runtime class dictionary)
- PveHudWidgetsStateComponent.PveHudWidgetsStateComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PveHudWidgetsStateComponent.WidgetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- PveHudWidgetsStateComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PveHudWidgetsStateComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:26Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
