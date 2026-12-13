# last_stand.ls_buff_effect_component_common runtime API

- Module: last_stand.ls_buff_effect_component_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:42Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### last_stand.ls_buff_effect_component_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "DynamicScriptComponent", 
    "LSBuffEffectComponentCommon", 
    "LSBuffSequenceVisibilityMode", 
    "absolute_import"
  ]
}

### last_stand.ls_buff_effect_component_common.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent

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

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.DynamicScriptComponent"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_LSBuffEffectComponentCommon__checkSniperModeAvailable", 
    "_LSBuffEffectComponentCommon__onCameraChanged", 
    "_SNIPER_MODES", 
    "_activateEffects", 
    "_componentConfigs", 
    "_deactivateEffects", 
    "_isActive", 
    "_isInSniperMode", 
    "_isVehicleObservedByAvatar", 
    "_isVisible", 
    "_needsListenToSniperMode", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onSniperModeChanged", 
    "_updateEffectsStatus", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isInSniperMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVehicleObservedByAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVisible

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._needsListenToSniperMode

- Kind: method
- Signature: (self, visibleTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._updateEffectsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
}

### last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "OTHERS", 
    "SELF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.ls_buff_effect_component_common.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.DynamicScriptComponent._isValid (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.DynamicScriptComponent.keyName (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.DynamicScriptComponent.spaceID (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__checkSniperModeAvailable (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._LSBuffEffectComponentCommon__onCameraChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._activateEffects (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._deactivateEffects (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVehicleObservedByAvatar (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isVisible (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._needsListenToSniperMode (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarReady (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onAvatarVehicleChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._onSniperModeChanged (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._updateEffectsStatus (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_METHOD → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon.onDestroy (Runtime class dictionary)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._componentConfigs (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isActive (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — DECLARES_PROPERTY → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon._isInSniperMode (Runtime property descriptor)
- last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common.LSBuffSequenceVisibilityMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.ls_buff_effect_component_common — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:42Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
