# GrinchCapturablePointComponent runtime API

- Module: GrinchCapturablePointComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:59Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### GrinchCapturablePointComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CapturablePointCommonDescr", 
    "CapturablePointEvent", 
    "DynamicScriptComponent", 
    "DynamicScriptComponentStub", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GRINCH_OCCUPANCY_COMPONENT_KEY", 
    "GrinchCapturablePointComponent", 
    "GrinchCapturablePointComponentDescr", 
    "GrinchOccupancyState", 
    "GrinchOwnershipState", 
    "IS_EDITOR", 
    "TYPE_CHECKING", 
    "_ComponentBase", 
    "absolute_import", 
    "capturablePointEventWrapper", 
    "division", 
    "g_eventBus", 
    "makeCallbackWeak", 
    "nextTick", 
    "registerReplicableComponent", 
    "wraps"
  ]
}

### GrinchCapturablePointComponent.CapturablePointCommonDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "capturablePointName", 
    "category", 
    "domain", 
    "maxPoints", 
    "pointsForInvader", 
    "rollbackPoints", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchCapturablePointComponent.CapturablePointEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### GrinchCapturablePointComponent.DynamicScriptComponent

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

### GrinchCapturablePointComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent.DynamicScriptComponent"
}

### GrinchCapturablePointComponent.DynamicScriptComponentStub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchCapturablePointComponent.EVENT_BUS_SCOPE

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

### GrinchCapturablePointComponent.EventPriority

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

### GrinchCapturablePointComponent.GRINCH_OCCUPANCY_COMPONENT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent._onUpdateRequested

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent._sendEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculateEstTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePointsPerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_currentPoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadersCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadingTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_isContested

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_ownershipState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent.GrinchCapturablePointComponent"
}

### GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr"
  ]
}

### GrinchCapturablePointComponent.GrinchOccupancyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CONTESTED", 
    "EMPTY", 
    "OCCUPIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### GrinchCapturablePointComponent.GrinchOwnershipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### GrinchCapturablePointComponent.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### GrinchCapturablePointComponent.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### GrinchCapturablePointComponent._ComponentBase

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

### GrinchCapturablePointComponent._ComponentBase._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent._ComponentBase.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchCapturablePointComponent._ComponentBase"
}

### GrinchCapturablePointComponent.capturablePointEventWrapper

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchCapturablePointComponent.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchCapturablePointComponent.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchCapturablePointComponent.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchCapturablePointComponent.wraps

- Kind: function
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

- GrinchCapturablePointComponent.CapturablePointCommonDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.CapturablePointEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- GrinchCapturablePointComponent.DynamicScriptComponentStub — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchCapturablePointComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchCapturablePointComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchCapturablePointComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchCapturablePointComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchCapturablePointComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchCapturablePointComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchCapturablePointComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchCapturablePointComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchCapturablePointComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturablePointComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr — INHERITS → grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — DECLARES_METHOD → GrinchCapturablePointComponent.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — INHERITS → GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchCapturablePointComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchOccupancyState — INHERITS → enum.IntEnum (Runtime class __bases__)
- GrinchCapturablePointComponent.GrinchOwnershipState — INHERITS → enum.IntEnum (Runtime class __bases__)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_METHOD → GrinchCapturablePointComponent._ComponentBase._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_METHOD → GrinchCapturablePointComponent._ComponentBase._onAvatarReady (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_METHOD → GrinchCapturablePointComponent._ComponentBase.onDestroy (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_METHOD → GrinchCapturablePointComponent._ComponentBase.onLeaveWorld (Runtime class dictionary)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_PROPERTY → GrinchCapturablePointComponent._ComponentBase._isAvatarReady (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_PROPERTY → GrinchCapturablePointComponent._ComponentBase._isValid (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_PROPERTY → GrinchCapturablePointComponent._ComponentBase.keyName (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase — DECLARES_PROPERTY → GrinchCapturablePointComponent._ComponentBase.spaceID (Runtime property descriptor)
- GrinchCapturablePointComponent._ComponentBase — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:29Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 40 relationships.
