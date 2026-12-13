# fun_random.gui.impl runtime API

- Module: fun_random.gui.impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:57Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 8, 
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
  "owner_class": "fun_random.gui.impl.FunRandomLoadoutConstants"
}

### fun_random.gui.impl.ShellTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

### fun_random.gui.impl.ShellTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

### fun_random.gui.impl.ShellTooltipBuilder._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

### fun_random.gui.impl.ShellTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.ShellTooltipBuilder"
}

### fun_random.gui.impl.registerFunRandomImpl

- Kind: function
- Signature: ()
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

- 2026-12-12T22:41:10Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
