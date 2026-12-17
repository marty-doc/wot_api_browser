# gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot runtime API

- Module: gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:58Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IntEnum", 
    "PrebattleShellAmmunitionSlot", 
    "ShellAmmunitionSlot", 
    "ShellBattleState"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getShellState", 
    "setShellState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.getShellState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.setShellState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIsInfinity", 
    "getMechanics", 
    "getMechanicsType", 
    "setCount", 
    "setIsInfinity", 
    "setMechanics"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getIsInfinity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setIsInfinity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/shell_ammunition_slot.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CURRENT", 
    "NEXT", 
    "NORMAL", 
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

- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.getShellState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.setShellState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getIsInfinity (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanics (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanicsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setIsInfinity (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setMechanics (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:58Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
