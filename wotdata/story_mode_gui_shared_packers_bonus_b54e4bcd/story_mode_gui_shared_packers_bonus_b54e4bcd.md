# story_mode.gui.shared.packers.bonus runtime API

- Module: story_mode.gui.shared.packers.bonus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:22Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### story_mode.gui.shared.packers.bonus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BonusUIPacker", 
    "ItemBonusUIPacker", 
    "ItemsBonusFormatter", 
    "SMItemBonusUIPacker", 
    "SMItemsBonusFormatter", 
    "absolute_import", 
    "getDefaultBonusPackersMap", 
    "getDefaultFormattersMap", 
    "getSMBonusPacker", 
    "getSMBonusPackersMap", 
    "getSMFormattersMap", 
    "typing"
  ]
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.ItemsBonusFormatter.getTooltip

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.ItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_itemsSortFunction"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/packers/bonus.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

### story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/packers/bonus.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.getDefaultFormattersMap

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
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.getSMBonusPacker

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
    "filename": "story_mode/scripts/client/story_mode/gui/shared/packers/bonus.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.getSMBonusPackersMap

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
    "filename": "story_mode/scripts/client/story_mode/gui/shared/packers/bonus.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.shared.packers.bonus.getSMFormattersMap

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
    "filename": "story_mode/scripts/client/story_mode/gui/shared/packers/bonus.py", 
    "first_line": 12, 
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

- story_mode.gui.shared.packers.bonus.BonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.BonusUIPacker.getContentId (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.BonusUIPacker.getPackers (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.BonusUIPacker.getToolTip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.BonusUIPacker.pack (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._pack (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._format (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getImages (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getItems (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.ItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.SMItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter — DECLARES_METHOD → story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter._getItems (Runtime class dictionary)
- story_mode.gui.shared.packers.bonus.SMItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- story_mode.gui.shared.packers.bonus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:22Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 29 relationships.
