# objects_hierarchy runtime API

- Module: objects_hierarchy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### objects_hierarchy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ExtraSlotsMapItem", 
    "PrefabsComposerComponent", 
    "PrefabsMapItem"
  ]
}

### objects_hierarchy.ExtraSlotsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "parentSlotName", 
    "slotName", 
    "transform"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### objects_hierarchy.ExtraSlotsMapItem.parentSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "objects_hierarchy.ExtraSlotsMapItem"
}

### objects_hierarchy.ExtraSlotsMapItem.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "objects_hierarchy.ExtraSlotsMapItem"
}

### objects_hierarchy.ExtraSlotsMapItem.transform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "objects_hierarchy.ExtraSlotsMapItem"
}

### objects_hierarchy.PrefabsComposerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### objects_hierarchy.PrefabsMapItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### objects_hierarchy.PrefabsMapItem.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "objects_hierarchy.PrefabsMapItem"
}

### objects_hierarchy.PrefabsMapItem.slot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "objects_hierarchy.PrefabsMapItem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- objects_hierarchy.ExtraSlotsMapItem — DECLARES_PROPERTY → objects_hierarchy.ExtraSlotsMapItem.parentSlotName (Runtime property descriptor)
- objects_hierarchy.ExtraSlotsMapItem — DECLARES_PROPERTY → objects_hierarchy.ExtraSlotsMapItem.slotName (Runtime property descriptor)
- objects_hierarchy.ExtraSlotsMapItem — DECLARES_PROPERTY → objects_hierarchy.ExtraSlotsMapItem.transform (Runtime property descriptor)
- objects_hierarchy.ExtraSlotsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- objects_hierarchy.PrefabsComposerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- objects_hierarchy.PrefabsMapItem — DECLARES_PROPERTY → objects_hierarchy.PrefabsMapItem.path (Runtime property descriptor)
- objects_hierarchy.PrefabsMapItem — DECLARES_PROPERTY → objects_hierarchy.PrefabsMapItem.slot (Runtime property descriptor)
- objects_hierarchy.PrefabsMapItem — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
