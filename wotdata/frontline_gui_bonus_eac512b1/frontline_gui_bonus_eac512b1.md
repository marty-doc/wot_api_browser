# frontline.gui.bonus runtime API

- Module: frontline.gui.bonus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:05Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### frontline.gui.bonus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EPIC_SELECT_BONUS_NAME", 
    "EPIC_SKILL_TOKEN_NAME", 
    "FrontlineSkillBonus", 
    "IntegralBonus", 
    "absolute_import", 
    "isBonusesEqual", 
    "mergeSelectable", 
    "typing"
  ]
}

### frontline.gui.bonus.EPIC_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.bonus.EPIC_SKILL_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### frontline.gui.bonus.FrontlineSkillBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### frontline.gui.bonus.IntegralBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "formatValue", 
    "getCount"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### frontline.gui.bonus.IntegralBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.bonus.IntegralBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.bonus.IntegralBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.bonus.IntegralBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.bonus.isBonusesEqual

- Kind: function
- Signature: (lhv, rhv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lhv", 
      "rhv"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/bonus.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.bonus.mergeSelectable

- Kind: function
- Signature: (frontlineLevel, startLvl, endLvl, bonuses, bonusesByLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "frontlineLevel", 
      "startLvl", 
      "endLvl", 
      "bonuses", 
      "bonusesByLvl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/bonus.py", 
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

- frontline.gui.bonus.FrontlineSkillBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- frontline.gui.bonus.IntegralBonus — DECLARES_METHOD → frontline.gui.bonus.IntegralBonus.formatValue (Runtime class dictionary)
- frontline.gui.bonus.IntegralBonus — DECLARES_METHOD → frontline.gui.bonus.IntegralBonus.getCount (Runtime class dictionary)
- frontline.gui.bonus.IntegralBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- frontline.gui.bonus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:05Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 5 relationships.
