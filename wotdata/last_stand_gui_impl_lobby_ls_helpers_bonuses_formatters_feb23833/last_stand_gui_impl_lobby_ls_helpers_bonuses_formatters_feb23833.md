# last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters runtime API

- Module: last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:36Z
- Symbols: 363
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "ArtefactsSettings", 
    "AwardsPacker", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BattlePassBonusFormatter", 
    "BoostersSettings", 
    "C11BonusArgs", 
    "CrewBooksBonusFormatter", 
    "Currency", 
    "CurtailingAwardsComposer", 
    "CustomizationTooltipContext", 
    "CustomizationsBonusFormatter", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonusFormatter", 
    "GUI_ITEM_TYPE", 
    "GoodiesBonusFormatter", 
    "ItemsBonusFormatter", 
    "LABEL_ALIGN", 
    "LSAwardsCustomizationsBonusFormatter", 
    "LSBattlePassBonusFormatter", 
    "LSBonusesAwardsComposer", 
    "LSCreditsBonusFormatter", 
    "LSCrewBooksBonusFormatter", 
    "LSCustomizationsBonusFormatter", 
    "LSDossierBonusFormatter", 
    "LSGoodiesBonusFormatter", 
    "LSItemsBonusFormatter", 
    "LSMetaPremiumDaysBonusFormatter", 
    "LSProgressPointsFormatter", 
    "LSTokenBonusFormatter", 
    "LSTokenBoosterFormatter", 
    "LSVehiclesAwardsBonusFormatter", 
    "LSVehiclesBonusFormatter", 
    "LS_RENT_VEHICLE_TOOLTIP", 
    "PREMIUM_ENTITLEMENTS", 
    "PostProcessTags", 
    "PreformattedBonus", 
    "PremiumDaysBonusFormatter", 
    "ProgressPointsSettings", 
    "ProjectionDecal", 
    "R", 
    "RES_ICONS", 
    "Rarity", 
    "SimpleBonusFormatter", 
    "Style", 
    "TEXT_ALIGNS", 
    "TEXT_FORMATTERS", 
    "TOOLTIPS_CONSTANTS", 
    "TokenBonusFormatter", 
    "VehiclesBonusFormatter", 
    "_IMAGE_FORMAT", 
    "_IMAGE_FORMAT_EXTEND", 
    "absolute_import", 
    "backport", 
    "formatCountLabel", 
    "getDefaultFormattersMap", 
    "getImgName", 
    "getLSBattleResultAwardFormatter", 
    "getLSBattleResultFormattersMap", 
    "getLSMetaAwardFormatter", 
    "getLSMetaAwardsFormattersMap", 
    "getLSMetaFormattersMap", 
    "lzip", 
    "makeTooltip", 
    "namedtuple", 
    "text_styles"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AWARDS_SIZES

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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ArtefactsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker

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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_format", 
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BoostersSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11BonusArgs(bonus, item, c11Item, data)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "c11Item", 
    "data", 
    "item"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11BonusArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11BonusArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.c11Item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getItems", 
    "_getLabelAlign", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getLabelAlign

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCustomizationBonus", 
    "_format", 
    "_formatBonusLabel", 
    "_getImage", 
    "_getImages", 
    "_getItemTypeName", 
    "_getUserName", 
    "_makePostprocessTags", 
    "c11n"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._createCustomizationBonus

- Kind: method
- Signature: (self, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonus", 
      "item", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImage

- Kind: method
- Signature: (cls, c11nItem, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "c11nItem", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImages

- Kind: method
- Signature: (cls, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "c11nItem"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getItemTypeName

- Kind: method
- Signature: (cls, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "c11nItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "c11nItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._makePostprocessTags

- Kind: method
- Signature: (self, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "c11nItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DOSSIER_ACHIEVEMENT_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DOSSIER_BADGE_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_format", 
    "_getBadgeImages", 
    "_getBadgeTooltipAlias", 
    "_getImages", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getUserName

- Kind: method
- Signature: (cls, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achievement"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getBoosters", 
    "_getDemountKitImages", 
    "_getImages", 
    "_getImagesRecertificationForm", 
    "_getMentoringLicenses", 
    "_getUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getBoosters

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getDemountKitImages

- Kind: method
- Signature: (cls, demountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "demountKit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImages

- Kind: method
- Signature: (cls, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImagesRecertificationForm

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getMentoringLicenses

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getUserName

- Kind: method
- Signature: (cls, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 2024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter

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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter.getTooltip

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter", 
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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LABEL_ALIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CENTER", 
    "RIGHT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getUserName"
  ], 
  "bases": [
    "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, c11nItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "c11nItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.BattlePassBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_packBonus", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CrewBooksBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ORDER", 
    "_createCustomizationBonus", 
    "_format", 
    "_getOverlayType", 
    "_getPriority", 
    "_getSubtypePriority"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.CustomizationsBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._createCustomizationBonus

- Kind: method
- Signature: (self, bonus, item, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonus", 
      "item", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getSubtypePriority

- Kind: method
- Signature: (self, c11item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "c11item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.DossierBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BOOSTERS_ORDER", 
    "_getBoosterSortKey", 
    "_getBoosters", 
    "_getDemountKitImages", 
    "_getImagesRecertificationForm", 
    "_getMentoringLicenses"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.GoodiesBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosterSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosters

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getDemountKitImages

- Kind: method
- Signature: (cls, demountKit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "demountKit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getImagesRecertificationForm

- Kind: method
- Signature: (cls, form)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "form"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getMentoringLicenses

- Kind: method
- Signature: (cls, form)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "form"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_CONSUMABLE_TYPE", 
    "_CREW_BATTLE_BOOSTER_TYPE", 
    "_DEVICE_BATTLE_BOOSTER_TYPE", 
    "_MODERNIZED_DEVICE_TYPE", 
    "_OPTIONAL_DEVICE_TYPE", 
    "_SUBTYPE_ORDER", 
    "_TROPHY_DEVICE_TYPE", 
    "_formatBonusLabel", 
    "_getItemSortKey", 
    "_getItemSubType", 
    "_getItems"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.ItemsBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSubType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.PremiumDaysBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BATTLE_VEHICLE_BONUS_X5_TOKEN_PREFIX1", 
    "_BATTLE_VEHICLE_BONUS_X5_TOKEN_PREFIX2", 
    "_formatComplexToken", 
    "_formatVehicleBattleX5BonusToken", 
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatVehicleBattleX5BonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBoosterName", 
    "_getFormattedBonus", 
    "_getParams"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getBoosterName

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getParams

- Kind: method
- Signature: (self, boosterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "isRent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_appendFormattedVehicle", 
    "_getItems", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.VehiclesBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._appendFormattedVehicle

- Kind: method
- Signature: (self, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LS_RENT_VEHICLE_TOOLTIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IS_PREFIX_BADGE", 
    "IS_SUFFIX_BADGE", 
    "getBadgeTag"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags.getBadgeTag

- Kind: method
- Signature: (cls, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badge"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getFormattedLabel", 
    "getHighlightIcon", 
    "getHighlightType", 
    "getImage", 
    "getOverlayIcon", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters._PreformattedBonus"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getFormattedLabel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightType

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayType

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format", 
    "_getImages", 
    "_getLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ProjectionDecal__getPreviewIcon", 
    "_ProjectionDecal__getPreviewParams", 
    "_ProjectionDecal__previewIcon", 
    "_matchVehicleTags", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "direction", 
    "formfactor", 
    "icon", 
    "iconByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "isWide", 
    "previewIcon", 
    "previewIconByProgressionLevel", 
    "previewIconRes", 
    "previewIconResByProgressionLevel", 
    "previewIconUrlByProgressionLevel", 
    "scaleFactorId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewIcon

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredHorizontally

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredOnlyVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.formfactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrlByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconResByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconUrlByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_getCompensationReason", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getLabel", 
    "_getLabelAlign", 
    "_getLabelFormatter", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "_isCompensation"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getCompensationReason

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getImages

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabel

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelAlign

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelFormatter

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getUserName

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._isCompensation

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style._Style__createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.alternateItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.canBeEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAdditionalOutfit

- Kind: method
- Signature: (self, level, season, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "season", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlteredOutfit

- Kind: method
- Signature: (self, itemType, itemID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlternateItem

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDependenciesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getRentInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getUpgradePrice

- Kind: method
- Signature: (self, currentLvl, targetLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLvl", 
      "targetLvl"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isInstallableOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionPurchasable

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequiredCanBeEdited

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.maxProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.rentCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBRComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatExchangeRateToken

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatLootBoxToken

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatPMToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatResource

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lootBox", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBox"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getTokenImages

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehiclesBonusFormatter__hasUniqueIcon", 
    "_appendFormattedVehicle", 
    "_format", 
    "_formatVehicle", 
    "_getImages", 
    "_getItems", 
    "_getLabel", 
    "_getUserName", 
    "_getVehicleLabel"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._VehiclesBonusFormatter__hasUniqueIcon

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._appendFormattedVehicle

- Kind: method
- Signature: (self, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._formatVehicle

- Kind: method
- Signature: (self, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "isRent"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getUserName

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getVehicleLabel

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters._IMAGE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters._IMAGE_FORMAT_EXTEND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.formatCountLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "count", 
      "defaultStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getDefaultFormattersMap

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

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getImgName

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSBattleResultAwardFormatter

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSBattleResultFormattersMap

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSMetaAwardFormatter

- Kind: function
- Signature: (isAwardsScreen=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isAwardsScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSMetaAwardsFormattersMap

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.getLSMetaFormattersMap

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
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/bonuses_formatters.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ArtefactsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.AwardsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BattlePassBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.BoostersSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.bonus (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.c11Item (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.data (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs.item (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.C11BonusArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getLabelAlign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CrewBooksBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.convertExternal (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.context (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._createCustomizationBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getItemTypeName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter._makePostprocessTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.CustomizationsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getBadgeTooltipAlias (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.DossierBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.GoodiesBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LABEL_ALIGN — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSAwardsCustomizationsBonusFormatter — INHERITS → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBattlePassBonusFormatter — INHERITS → gui.server_events.awards_formatters.BattlePassBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSBonusesAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCreditsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCrewBooksBonusFormatter — INHERITS → gui.server_events.awards_formatters.CrewBooksBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._createCustomizationBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter._getSubtypePriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSCustomizationsBonusFormatter — INHERITS → gui.server_events.awards_formatters.CustomizationsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSDossierBonusFormatter — INHERITS → gui.server_events.awards_formatters.DossierBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosterSortKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getDemountKitImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getImagesRecertificationForm (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter._getMentoringLicenses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSGoodiesBonusFormatter — INHERITS → gui.server_events.awards_formatters.GoodiesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSortKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItemSubType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.ItemsBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSMetaPremiumDaysBonusFormatter — INHERITS → gui.server_events.awards_formatters.PremiumDaysBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSProgressPointsFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._formatVehicleBattleX5BonusToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getBoosterName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter._getParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSTokenBoosterFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesAwardsBonusFormatter — INHERITS → gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._appendFormattedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.LSVehiclesBonusFormatter — INHERITS → gui.server_events.awards_formatters.VehiclesBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags.getBadgeTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PostProcessTags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PreformattedBonus — INHERITS → gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.PremiumDaysBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.isWide (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.direction (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.formfactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.iconUrl (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIcon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.previewIconRes (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.ProjectionDecal — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getResource (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getCompensationReason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getHighlightType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelAlign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getLabelFormatter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter._isCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.SimpleBonusFormatter — INHERITS → gui.server_events.awards_formatters.AwardFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style._Style__createOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.canBeEditedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAdditionalOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlteredOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getAlternateItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDependenciesIntCDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getRentInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.getUpgradePrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isInstallableOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isItemInstallable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionPurchasable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWide (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.alternateItems (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.changeableSlotTypes (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.is3D (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isEditable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isLockedOnVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressionRequired (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isProgressive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.isWithSerialNumber (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.maxProgressionLevel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.modelsSet (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.rentCount (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.serialNumber (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userType (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style.userTypeID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.Style — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.TokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._VehiclesBonusFormatter__hasUniqueIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._appendFormattedVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._format (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._formatVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getImages (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter._getVehicleLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters.VehiclesBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:36Z | runtime_introspection | Read-only REPL inventory: 363 symbols and 346 relationships.
