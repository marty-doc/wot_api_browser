# gui.Scaleform.daapi.view.lobby.server_events.awards_formatters runtime API

- Module: gui.Scaleform.daapi.view.lobby.server_events.awards_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:43Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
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
  "attribute_count": 5, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassPointsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassStyleProgressFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BattlePassTextBonusesPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BlueprintsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper.getTextStrings

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.BonusesHelper"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewBookFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.accumulateBonuses

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CrewSkinFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CustomizationsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.DossierFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.NewStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleAwardsPacker"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.OldStyleBonusesFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.addFormatter

- Kind: method
- Signature: (self, formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer.getPreformattedBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.QuestsBonusComposer"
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
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.SimpleBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter.extractFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TextBonusFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter.getOrder

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.VehiclesFormatter"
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
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.formatBlueprint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFormattersMap

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getPostBattleAwardsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getTextFormattersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.localizeSkinName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.viewvalues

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

- 2026-12-13T12:27:43Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 67 relationships.
