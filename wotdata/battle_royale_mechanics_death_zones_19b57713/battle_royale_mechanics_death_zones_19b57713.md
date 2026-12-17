# battle_royale.mechanics.death_zones runtime API

- Module: battle_royale.mechanics.death_zones
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:25Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### battle_royale.mechanics.death_zones

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ArenaInfoDeathZonesComponent", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DeathZoneComponentSettings", 
    "DeathZoneDrawSystem", 
    "DeathZoneEvent", 
    "DeathZoneWallParameters", 
    "EVENT_BUS_SCOPE", 
    "IS_CLIENT", 
    "Math", 
    "ZONES_SIZE", 
    "ZONE_STATE", 
    "_INVISIBLE_DOWN", 
    "_INVISIBLE_LEFT", 
    "_INVISIBLE_RIGHT", 
    "_INVISIBLE_UP", 
    "_UPDATE_PERIOD", 
    "absolute_import", 
    "g_eventBus", 
    "idxFrom", 
    "namedtuple", 
    "registerComponent", 
    "zoneIdFrom"
  ]
}

### battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onAvatarReady", 
    "setNested_activeZones", 
    "setSlice_activeZones"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoDeathZonesComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent.setNested_activeZones

- Kind: method
- Signature: (self, changePath, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoDeathZonesComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent.setSlice_activeZones

- Kind: method
- Signature: (self, path, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ArenaInfoDeathZonesComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.mechanics.death_zones.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.ComponentProperty"
}

### battle_royale.mechanics.death_zones.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.ComponentProperty"
}

### battle_royale.mechanics.death_zones.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.mechanics.death_zones.ComponentProperty"
}

### battle_royale.mechanics.death_zones.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.mechanics.death_zones.ComponentProperty"
}

### battle_royale.mechanics.death_zones.DeathZoneComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "activeCentarAlpha", 
    "activeCenterHeight", 
    "activeColor", 
    "activeEnableCenter", 
    "activeGroundLineAlpha", 
    "activeGroundLineHeight", 
    "activeMaxAlpha", 
    "activeWallHeight", 
    "category", 
    "domain", 
    "editorTitle", 
    "waitingCentarAlpha", 
    "waitingCenterHeight", 
    "waitingColor", 
    "waitingEnableCenter", 
    "waitingGroundLineAlpha", 
    "waitingGroundLineHeight", 
    "waitingMaxAlpha", 
    "waitingWallHeight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DeathZonesIterate", 
    "Reactions", 
    "SettingsCreate", 
    "_DeathZoneDrawSystem__getBoundingBox", 
    "_checkSide", 
    "_drawZones", 
    "_setBoundsVisibility", 
    "_updateZones", 
    "commonUpdate", 
    "onMappingLoaded", 
    "onProcess", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem._DeathZoneDrawSystem__getBoundingBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem._checkSide

- Kind: method
- Signature: (self, x, y, mask, state, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "mask", 
      "state", 
      "deathZones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem._drawZones

- Kind: method
- Signature: (self, zoneID, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneID", 
      "deathZones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem._setBoundsVisibility

- Kind: method
- Signature: (self, x, y, state, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "state", 
      "deathZones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem._updateZones

- Kind: method
- Signature: (self, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deathZones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem.onProcess

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneDrawSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneDrawSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/mechanics/death_zones.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_DEATH_ZONE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DeathZoneWallParameters(enableCenter, maxAlpha, centerAlpha, wallHeight, centerHeight, color, groundLineHeight, groundLineAlpha)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centerAlpha", 
    "centerHeight", 
    "color", 
    "enableCenter", 
    "groundLineAlpha", 
    "groundLineHeight", 
    "maxAlpha", 
    "wallHeight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DeathZoneWallParameters object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DeathZoneWallParameters object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.centerAlpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.centerHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.enableCenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.groundLineAlpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.groundLineHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.maxAlpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.DeathZoneWallParameters.wallHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.mechanics.death_zones.DeathZoneWallParameters"
}

### battle_royale.mechanics.death_zones.EVENT_BUS_SCOPE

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

### battle_royale.mechanics.death_zones.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.mechanics.death_zones.ZONES_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.mechanics.death_zones.ZONE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.mechanics.death_zones._INVISIBLE_DOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.mechanics.death_zones._INVISIBLE_LEFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.mechanics.death_zones._INVISIBLE_RIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.mechanics.death_zones._INVISIBLE_UP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.mechanics.death_zones._UPDATE_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battle_royale.mechanics.death_zones.idxFrom

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "zoneId", 
      "zoneSize"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "10"
    ], 
    "filename": "battle_royale/scripts/common/death_zones_helpers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.mechanics.death_zones.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.mechanics.death_zones.zoneIdFrom

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "y", 
      "zoneSize"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "10"
    ], 
    "filename": "battle_royale/scripts/common/death_zones_helpers.py", 
    "first_line": 31, 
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

- battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent — DECLARES_METHOD → battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent._onAvatarReady (Runtime class dictionary)
- battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent — DECLARES_METHOD → battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent.setNested_activeZones (Runtime class dictionary)
- battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent — DECLARES_METHOD → battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent.setSlice_activeZones (Runtime class dictionary)
- battle_royale.mechanics.death_zones.ArenaInfoDeathZonesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- battle_royale.mechanics.death_zones.ComponentProperty — DECLARES_METHOD → battle_royale.mechanics.death_zones.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.mechanics.death_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.ComponentProperty.index (Runtime property descriptor)
- battle_royale.mechanics.death_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.mechanics.death_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.ComponentProperty.name (Runtime property descriptor)
- battle_royale.mechanics.death_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.mechanics.death_zones.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.mechanics.death_zones.DeathZoneComponentSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem._DeathZoneDrawSystem__getBoundingBox (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem._checkSide (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem._drawZones (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem._setBoundsVisibility (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem._updateZones (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem.commonUpdate (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem.onMappingLoaded (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem.onProcess (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneDrawSystem.periodUpdate (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneDrawSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.mechanics.death_zones.DeathZoneEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneWallParameters._asdict (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneWallParameters._make (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_METHOD → battle_royale.mechanics.death_zones.DeathZoneWallParameters._replace (Runtime class dictionary)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.centerAlpha (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.centerHeight (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.color (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.enableCenter (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.groundLineAlpha (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.groundLineHeight (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.maxAlpha (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — DECLARES_PROPERTY → battle_royale.mechanics.death_zones.DeathZoneWallParameters.wallHeight (Runtime property descriptor)
- battle_royale.mechanics.death_zones.DeathZoneWallParameters — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.mechanics.death_zones.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.mechanics.death_zones.ZONE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.mechanics.death_zones — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.mechanics.death_zones — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.mechanics.death_zones — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:25Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 39 relationships.
