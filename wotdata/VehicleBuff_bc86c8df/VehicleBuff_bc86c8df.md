# VehicleBuff runtime API

- Module: VehicleBuff
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:31Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### VehicleBuff

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "VehicleBuff", 
    "ViewStateComponent", 
    "absolute_import"
  ]
}

### VehicleBuff.VehicleBuff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

### VehicleBuff.ViewStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleBuff.ViewStateComponent._invalidateViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

### VehicleBuff.ViewStateComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

### VehicleBuff.ViewStateComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

### VehicleBuff.ViewStateComponent.set_isActive

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

### VehicleBuff.ViewStateComponent.set_timeInterval

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleBuff.VehicleBuff — INHERITS → view_state_component.ViewStateComponent (Runtime class __bases__)
- VehicleBuff.ViewStateComponent — DECLARES_METHOD → VehicleBuff.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- VehicleBuff.ViewStateComponent — DECLARES_METHOD → VehicleBuff.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- VehicleBuff.ViewStateComponent — DECLARES_METHOD → VehicleBuff.ViewStateComponent.onDestroy (Runtime class dictionary)
- VehicleBuff.ViewStateComponent — DECLARES_METHOD → VehicleBuff.ViewStateComponent.set_isActive (Runtime class dictionary)
- VehicleBuff.ViewStateComponent — DECLARES_METHOD → VehicleBuff.ViewStateComponent.set_timeInterval (Runtime class dictionary)
- VehicleBuff.ViewStateComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:31Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
