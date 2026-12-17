# fun_random.messenger.formatters.loot_box_auto_open_subformatters runtime API

- Module: fun_random.messenger.formatters.loot_box_auto_open_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:23Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters.loot_box_auto_open_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AsyncAutoLootBoxSubFormatter", 
    "CurtailingAwardsComposer", 
    "FunAssetPacksMixin", 
    "FunRandomLootBoxTypes", 
    "FunRandomLootboxAutoOpenFormatter", 
    "FunRandomMessageAwardsComposer", 
    "FunRandomProgressionStageMessageDecorator", 
    "IItemsCache", 
    "LABEL_ALIGN", 
    "LootBoxCompensationTooltipTypes", 
    "LootBoxTokensBonus", 
    "MAIN_REWARD_GAP", 
    "MAIN_REWARD_PADDING", 
    "MAX_AWARDS_COUNT", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "SMALL_REWARD_GAP", 
    "TOOLTIPS_CONSTANTS", 
    "VehiclesBonus", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "first", 
    "g_settings", 
    "getFunAwardsPacker", 
    "getMergedCompensatedBonuses", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getVehicleUIData", 
    "listitems", 
    "text_styles", 
    "viewitems"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.AWARDS_SIZES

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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.AsyncAutoLootBoxSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer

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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FunRandomLootboxAutoOpenFormatter__MESSAGE_TEMPLATE", 
    "_FunRandomLootboxAutoOpenFormatter__getRawBonuses", 
    "_collectBonusesData", 
    "_isBoxOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._FunRandomLootboxAutoOpenFormatter__getRawBonuses

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._collectBonusesData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._isBoxOfThisGroup

- Kind: method
- Signature: (cls, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FunRandomMessageAwardsComposer__packCompensationData", 
    "_packBonus", 
    "_packMergedBonuses", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._FunRandomMessageAwardsComposer__packCompensationData

- Kind: method
- Signature: (self, bonus, bonusDict, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonus", 
      "bonusDict", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer", 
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
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer", 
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
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/loot_box_auto_open_subformatters.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FunRandomProgressionStageMessageDecorator__updateButtons", 
    "_FunRandomProgressionStageMessageDecorator__updateProgression", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LABEL_ALIGN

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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "CREW_SKINS", 
    "VEHICLE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/loot_box_compensation_tooltip_types.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MAIN_REWARD_GAP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MAIN_REWARD_PADDING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MAX_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData", 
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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.SMALL_REWARD_GAP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.TOOLTIPS_CONSTANTS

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

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.getFunAwardsPacker

- Kind: function
- Signature: (isSpecial=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isSpecial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.getMergedCompensatedBonuses

- Kind: function
- Signature: (rewardsDicts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardsDicts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.getVehicleUIData

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.loot_box_auto_open_subformatters.viewitems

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
    "first_line": 272, 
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

- fun_random.messenger.formatters.loot_box_auto_open_subformatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.AsyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AutoLootBoxSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.AsyncAutoLootBoxSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootBoxTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._FunRandomLootboxAutoOpenFormatter__getRawBonuses (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._collectBonusesData (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter._isBoxOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomLootboxAutoOpenFormatter — INHERITS → messenger.formatters.auto_boxes_subformatters.AsyncAutoLootBoxSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._FunRandomMessageAwardsComposer__packCompensationData (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._packBonus (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer._packMergedBonuses (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomMessageAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator._make (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator.clear (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.FunRandomProgressionStageMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.fini (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.init (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.update (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.items (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LABEL_ALIGN — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes._initialize (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxCompensationTooltipTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.format (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getBox (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData.data (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.compensation (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.format (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.formatValue (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.formattedList (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getIcon (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getIconLabel (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentBattles (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentCycle (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentDays (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentInfo (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentSeason (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getRentWins (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getVehicles (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — DECLARES_METHOD → fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- fun_random.messenger.formatters.loot_box_auto_open_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:23Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 100 relationships.
