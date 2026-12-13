# gui.battle_pass.battle_pass_award runtime API

- Module: gui.battle_pass.battle_pass_award
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:29Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_award

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BattlePassAwardsManager", 
    "BonusesLayoutController", 
    "absolute_import", 
    "awardsFactory", 
    "extractCompensationMoney", 
    "findFirst", 
    "getNonQuestBonuses", 
    "mergeBonuses", 
    "splitBonuses", 
    "typing", 
    "viewitems"
  ]
}

### gui.battle_pass.battle_pass_award.BATTLE_PASS_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.getBigIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.hideInvisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.sortBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.uniteTokenBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BonusesLayoutController__loadLayout", 
    "_BonusesLayoutController__parseOverride", 
    "_BonusesLayoutController__parseSection", 
    "getBigIcon", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseOverride

- Kind: method
- Signature: (cls, storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseSection

- Kind: method
- Signature: (cls, storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getBigIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.BonusesLayoutController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

### gui.battle_pass.battle_pass_award.awardsFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.extractCompensationMoney

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.splitBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_award.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__loadLayout (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseOverride (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController.getIsVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController.getPriority (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.battle_pass_award.BonusesLayoutController.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_award — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:25Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 16 relationships.
