# gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:31Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "VehicleCompareCommonViewMeta", 
    "VehicleCompareConfiguratorMainMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "closeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareCommonViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta.as_showViewS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorMainMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareCommonViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:31Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
