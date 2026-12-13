# holiday_ops_client_cgf_module runtime API

- Module: holiday_ops_client_cgf_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:27Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### holiday_ops_client_cgf_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AppearanceDelayComponent", 
    "CGF", 
    "GraphicsPreferenceComponent", 
    "HangEffectsOwner", 
    "HolidayOpsModule", 
    "LobbyCustomizableObjectsSystem", 
    "NySlotComponent", 
    "NyToyInfoComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

### holiday_ops_client_cgf_module.AppearanceDelayComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "delay", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.GraphicsPreferenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "graphicsPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.HangEffectsOwner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.HolidayOpsModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "DelayActivated", 
    "DelayDeactivated", 
    "GunEffectsActivated", 
    "PreferencesActivated", 
    "Reactions", 
    "SlotActivated", 
    "SlotComponentAccess", 
    "SlotDeactivated", 
    "ToyInfoActivated", 
    "ToyInfoHandlerAccess", 
    "_LobbyCustomizableObjectsSystem__clearToys", 
    "_LobbyCustomizableObjectsSystem__isUnderNoEffectNode", 
    "_LobbyCustomizableObjectsSystem__loadToys", 
    "_LobbyCustomizableObjectsSystem__removeToys", 
    "_hoController", 
    "onAppearanceDelayAdded", 
    "onAppearanceDelayRemoved", 
    "onCustomizableSlotAdded", 
    "onCustomizableSlotRemoved", 
    "onGraphicsPreferenceAdded", 
    "onHangEffectsOwnerAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onToyInfoAdded", 
    "update", 
    "updateSlot", 
    "updateSlotHighlight", 
    "updateSlots"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys

- Kind: method
- Signature: (self, slotId, nodeId, toyDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded

- Kind: method
- Signature: (self, go, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded

- Kind: method
- Signature: (self, go, graphicsPreference)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onToyInfoAdded

- Kind: method
- Signature: (self, toyInfo, go, toyInfoHandlerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlotHighlight

- Kind: method
- Signature: (self, slotId, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlots

- Kind: method
- Signature: (self, slotsInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

### holiday_ops_client_cgf_module.NySlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "defaultToy", 
    "editorTitle", 
    "hoverEffect", 
    "id", 
    "toyType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.NyToyInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_client_cgf_module.registerModule

- Kind: function
- Signature: (cls)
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

- holiday_ops_client_cgf_module.AppearanceDelayComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.GraphicsPreferenceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.HangEffectsOwner — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.HolidayOpsModule — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onToyInfoAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.update (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlot (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlotHighlight (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — DECLARES_METHOD → holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlots (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- holiday_ops_client_cgf_module.NySlotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.NyToyInfoComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:27Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
