# gui.Scaleform.locale.STORE runtime API

- Module: gui.Scaleform.locale.STORE
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:22Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.locale.STORE

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOG_WARNING", 
    "STORE"
  ]
}

### gui.Scaleform.locale.STORE.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.locale.STORE.STORE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CONGRATULATIONANIM_BACKLABEL", 
    "CONGRATULATIONANIM_BUYINGLABEL", 
    "CONGRATULATIONANIM_COLLECTIBLELABEL", 
    "CONGRATULATIONANIM_CONFIRMLABEL", 
    "CONGRATULATIONANIM_DESCRIPTIONLABEL_STYLE", 
    "CONGRATULATIONANIM_RESTORELABEL", 
    "CONGRATULATIONANIM_SHOWPREVIEWBTNLABEL", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT30DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT3DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT7DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTALLDAYS_ENUM", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTANY", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTUNLIM", 
    "RENTALTERMSELECTIONPOPOVER_TITLELABEL", 
    "SELLCONFIRMATIONPOPOVER_PRICELABEL", 
    "SELLCONFIRMATIONPOPOVER_TITLELABEL", 
    "getRentTermDays"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.locale.STORE.STORE.getRentTermDays

- Kind: method
- Signature: (cls, days)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.locale.STORE.STORE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "days"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/STORE.py", 
    "first_line": 36, 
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

- gui.Scaleform.locale.STORE.STORE — DECLARES_METHOD → gui.Scaleform.locale.STORE.STORE.getRentTermDays (Runtime class dictionary)
- gui.Scaleform.locale.STORE.STORE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:22Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
