# gui.Scaleform.daapi.view.lobby.server_events.awards_formatters runtime API

- Module: gui.Scaleform.daapi.view.lobby.server_events.awards_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:47Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "BattlePassPointsFormatter", 
    "BattlePassStyleProgressFormatter", 
    "BattlePassTextBonusesPacker", 
    "BlueprintsBonusSubtypes", 
    "BlueprintsFormatter", 
    "BonusesHelper", 
    "CrewBookFormatter", 
    "CrewSkinFormatter", 
    "CustomizationsFormatter", 
    "DossierFormatter", 
    "NAMES", 
    "NEW_STYLE_FORMATTED_BONUSES", 
    "NewStyleBonusComposer", 
    "NewStyleBonusFormatter", 
    "OldStyleAwardsPacker", 
    "OldStyleBonusFormatter", 
    "OldStyleBonusesFormatter", 
    "QuestsBonusComposer", 
    "R", 
    "SIMPLE_BONUSES_MAX_ITEMS", 
    "SimpleBonusFormatter", 
    "TextBonusFormatter", 
    "VehiclesFormatter", 
    "_DISPLAYED_AWARDS_COUNT", 
    "_EMPTY_STRING", 
    "_END_LINE_SEPARATOR", 
    "_joinUpToMax", 
    "absolute_import", 
    "backport", 
    "formatBlueprint", 
    "formatters", 
    "getFormattersMap", 
    "getPostBattleAwardsPacker", 
    "getTextFormattersMap", 
    "localizeSkinName", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "accumulateBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "accumulateBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter.accumulateBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ORDER", 
    "accumulateBonuses", 
    "extractFormattedBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addLineSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter", 
    "getTextStrings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "getters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getTextStrings

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_formatBook", 
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter._formatBook

- Kind: method
- Signature: (cls, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_formatCrewSkin", 
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter._formatCrewSkin

- Kind: method
- Signature: (cls, skin, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "skin", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.LootBoxBonusComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.accumulateBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addLineSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses", 
    "getOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addLineSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFormattedBonuses"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packBonus", 
    "_packBonuses", 
    "addFormatter", 
    "getFormattedBonuses", 
    "getPreformattedBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.addFormatter

- Kind: method
- Signature: (self, formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SIMPLE_BONUSES_MAX_ITEMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.accumulateBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addLineSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "extractFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.accumulateBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "addLineSeparator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "accumulateBonuses", 
    "getOrder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.accumulateBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._DISPLAYED_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._END_LINE_SEPARATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters._joinUpToMax

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "array", 
      "separator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ", "
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.formatBlueprint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFormattersMap

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getPostBattleAwardsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getTextFormattersMap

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.localizeSkinName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewSkin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker — INHERITS → gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getParameter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter._formatBook (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter._formatCrewSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.LootBoxBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker._getBonusFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker — INHERITS → gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.extractFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.accumulateBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.getOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.awards_formatters — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:47Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 67 relationships.
