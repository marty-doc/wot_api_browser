# items.components.gun_installation_components runtime API

- Module: items.components.gun_installation_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:04Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.components.gun_installation_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "GunInstallationSlot", 
    "absolute_import", 
    "component_constants", 
    "shared_components", 
    "typing"
  ]
}

### items.components.gun_installation_components.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.components.gun_installation_components.GunInstallationSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.gun_installation_components.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_installation_components.GunInstallationSlot.getPartSlotNameByIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_installation_components.GunInstallationSlot.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_installation_components.GunInstallationSlot.isMainInstallation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_installation_components.GunInstallationSlot.isMainInstallationIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_installation_components.GunInstallationSlot.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

### items.components.gun_installation_components.GunInstallationSlot.partSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_installation_components.GunInstallationSlot"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.gun_installation_components.GunInstallationSlot — DECLARES_METHOD → items.components.gun_installation_components.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_METHOD → items.components.gun_installation_components.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_METHOD → items.components.gun_installation_components.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_METHOD → items.components.gun_installation_components.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_METHOD → items.components.gun_installation_components.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_PROPERTY → items.components.gun_installation_components.GunInstallationSlot.objectSlots (Runtime property descriptor)
- items.components.gun_installation_components.GunInstallationSlot — DECLARES_PROPERTY → items.components.gun_installation_components.GunInstallationSlot.partSlotName (Runtime property descriptor)
- items.components.gun_installation_components.GunInstallationSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.gun_installation_components — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.components.gun_installation_components — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.components.gun_installation_components — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:04Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
