# battle_royale.gui.constants runtime API

- Module: battle_royale.gui.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:52Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### battle_royale.gui.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AmmoTypes", 
    "BATTLE_ROYALE_VEHICLES_INVOICE", 
    "BR_COIN", 
    "BR_EQUIPMENTS_WITH_MESSAGES", 
    "BR_QUEST_ID_PREFIX", 
    "BattleRoyaleComponents", 
    "BattleRoyaleEquipments", 
    "BattleRoyaleModeState", 
    "BattleRoyalePerfProblems", 
    "BattleRoyaleSubMode", 
    "ParamTypes", 
    "ROYALE_POSTBATTLE_REWARDS_COUNT", 
    "STP_COIN", 
    "SUB_MODE_ID_KEY", 
    "absolute_import", 
    "enum"
  ]
}

### battle_royale.gui.constants.AmmoTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASIC_SHELL", 
    "CHARGE1", 
    "CHARGE2", 
    "CHARGE3", 
    "CHARGE4", 
    "CHARGES", 
    "ITEM", 
    "PREMIUM_SHELL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.BATTLE_ROYALE_VEHICLES_INVOICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.constants.BR_COIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.constants.BR_QUEST_ID_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.constants.BattleRoyaleComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FIRE_CIRCLE", 
    "SHOT_PASSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.BattleRoyaleModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.constants.BattleRoyalePerfProblems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.ParamTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONST", 
    "DELTA", 
    "SIMPLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.constants.ROYALE_POSTBATTLE_REWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.constants.STP_COIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.constants.SUB_MODE_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.constants.AmmoTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants.BattleRoyaleComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants.BattleRoyaleModeState — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.constants.BattleRoyalePerfProblems — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants.ParamTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:52Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 8 relationships.
