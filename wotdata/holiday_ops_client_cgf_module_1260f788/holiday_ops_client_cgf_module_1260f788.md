# holiday_ops_client_cgf_module runtime API

- Module: holiday_ops_client_cgf_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:55Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### holiday_ops_client_cgf_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 3, 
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
  "attribute_count": 3, 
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
  "attribute_count": 2, 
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
  "attribute_count": 5, 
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
  "attribute_count": 28, 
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
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys

- Kind: method
- Signature: (self, slotId, nodeId, toyDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "nodeId", 
      "toyDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded

- Kind: method
- Signature: (self, go, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotComponent", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved

- Kind: method
- Signature: (self, slotComponent, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotComponent", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded

- Kind: method
- Signature: (self, go, graphicsPreference)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "graphicsPreference"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onToyInfoAdded

- Kind: method
- Signature: (self, toyInfo, go, toyInfoHandlerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "toyInfo", 
      "go", 
      "toyInfoHandlerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "slotId", 
      "toyId", 
      "slotComponentAccess", 
      "playEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlotHighlight

- Kind: method
- Signature: (self, slotId, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlots

- Kind: method
- Signature: (self, slotsInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsInfoList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/cgf_components/lobby_customization_components.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_client_cgf_module.NySlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 144, 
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

- 2026-12-17T12:56:55Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
