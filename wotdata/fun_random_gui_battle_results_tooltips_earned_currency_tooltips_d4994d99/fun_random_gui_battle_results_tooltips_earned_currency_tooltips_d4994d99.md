# fun_random.gui.battle_results.tooltips.earned_currency_tooltips runtime API

- Module: fun_random.gui.battle_results.tooltips.earned_currency_tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:16Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CurrenciesConstants", 
    "CurrencyType", 
    "FunCreditsPacker", 
    "FunCrystalsPacker", 
    "FunEarnedCurrencyTooltipsPacker", 
    "FunGoldPacker", 
    "FunTmenXpPacker", 
    "FunXpPacker", 
    "ITooltipPacker", 
    "absolute_import", 
    "typing"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrenciesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CURRENCY_VALUES_PACKERS", 
    "packTooltip"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/tooltips/earned_currency_tooltips.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.xp_packer.XpPacker"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 45, 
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

- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCreditsPacker — INHERITS → gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunCrystalsPacker — INHERITS → gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunEarnedCurrencyTooltipsPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ITooltipPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunGoldPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunTmenXpPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.FunXpPacker — INHERITS → gui.battle_results.presenters.packers.economics.xp_packer.XpPacker (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker — DECLARES_METHOD → fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker.packTooltip (Runtime class dictionary)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips.ITooltipPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.tooltips.earned_currency_tooltips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:16Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
