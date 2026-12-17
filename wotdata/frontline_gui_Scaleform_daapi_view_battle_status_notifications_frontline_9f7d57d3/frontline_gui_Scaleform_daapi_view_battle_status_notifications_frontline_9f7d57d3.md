# frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:54Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "absolute_import", 
    "getEquipmentById", 
    "getSmokeDataByPredicate", 
    "vehicles"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers.getEquipmentById

- Kind: function
- Signature: (equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipmentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers.getSmokeDataByPredicate

- Kind: function
- Signature: (smokeInfo, teamPredicate, postEffectPredicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "smokeInfo", 
      "teamPredicate", 
      "postEffectPredicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.py", 
    "first_line": 10, 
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

- frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:54Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
