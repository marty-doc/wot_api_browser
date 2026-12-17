# fun_random.gui.impl runtime API

- Module: fun_random.gui.impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:32Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FunRandomLoadoutConstants", 
    "PANEL_SLOT_TOOLTIPS", 
    "ShellTooltipBuilder", 
    "absolute_import", 
    "gen", 
    "lobby", 
    "registerFunRandomImpl"
  ]
}

### fun_random.gui.impl.FunRandomLoadoutConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_ABILITIES_GROUP", 
    "FUN_RANDOM_CUSTOM_ABILITIES", 
    "FUN_RANDOM_CUSTOM_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.FunRandomLoadoutConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.FunRandomLoadoutConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/fun_random_loadout_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.ShellTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShellTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### fun_random.gui.impl.ShellTooltipBuilder._getInSlotTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.ShellTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.ShellTooltipBuilder._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.ShellTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.registerFunRandomImpl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/__init__.py", 
    "first_line": 9, 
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

- fun_random.gui.impl.FunRandomLoadoutConstants — DECLARES_METHOD → fun_random.gui.impl.FunRandomLoadoutConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.FunRandomLoadoutConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.ShellTooltipBuilder — DECLARES_METHOD → fun_random.gui.impl.ShellTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder — DECLARES_METHOD → fun_random.gui.impl.ShellTooltipBuilder._getSlotItem (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder — DECLARES_METHOD → fun_random.gui.impl.ShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder — DECLARES_METHOD → fun_random.gui.impl.ShellTooltipBuilder.getVehicle (Runtime class dictionary)
- fun_random.gui.impl.ShellTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- fun_random.gui.impl — IMPORTS → fun_random.gui.impl.gen (Runtime module namespace reference)
- fun_random.gui.impl — IMPORTS → fun_random.gui.impl.lobby (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:32Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
