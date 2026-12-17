# gui.battle_control.controllers.hit_direction_ctrl.base runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:19Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "Enum", 
    "HitDirection", 
    "HitType", 
    "IHitIndicator", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.base.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.base.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HitDirection__hitData", 
    "_HitDirection__idx", 
    "_HitDirection__indicator", 
    "_HitDirection__isShown", 
    "_HitDirection__startTime", 
    "clear", 
    "getHitData", 
    "getIndex", 
    "getIndicator", 
    "getStartTime", 
    "getTimeLeft", 
    "hide", 
    "isShown", 
    "redraw", 
    "setIndicator", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getHitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getIndicator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.isShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.redraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.setIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "extend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.HitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "setVisible", 
    "showHitDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "hitData", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 29, 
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

- gui.battle_control.controllers.hit_direction_ctrl.base.Enum — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getHitData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getStartTime (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.hide (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.isShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.redraw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection.show (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitDirection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.base.HitType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.destroy (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getDuration (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.getHitType (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.hideHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator.showHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.base — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:19Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
