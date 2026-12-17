# gui.shared.tooltips.crew_book runtime API

- Module: gui.shared.tooltips.crew_book
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:53Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.crew_book

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BlocksTooltipData", 
    "CrewBookTooltipDataBlock", 
    "TOOLTIP_TYPE", 
    "absolute_import", 
    "formatters", 
    "text_styles"
  ]
}

### gui.shared.tooltips.crew_book.BlocksTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getContentMargin", 
    "_getHighLightType", 
    "_getWidth", 
    "_packBlocks", 
    "_setContentMargin", 
    "_setMargins", 
    "_setWidth", 
    "addAdvancedBlock", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._getContentMargin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._getHighLightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._getWidth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._setContentMargin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "top", 
      "left", 
      "bottom", 
      "right"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._setMargins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "afterBlock", 
      "afterSeparator"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "10", 
      "17"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData._setWidth

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData.addAdvancedBlock

- Kind: method
- Signature: (cls, data, disableAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "disableAnim"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.crew_book.BlocksTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/crew_book.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.crew_book.TOOLTIP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.crew_book.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.crew_book.BlocksTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock — DECLARES_METHOD → gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.crew_book.CrewBookTooltipDataBlock — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.crew_book.TOOLTIP_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.crew_book — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.crew_book — IMPORTS → gui.shared.tooltips.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:53Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
