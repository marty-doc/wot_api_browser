# battle_royale.messenger.formatters.service_channel runtime API

- Module: battle_royale.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:26Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### battle_royale.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BRProgressionAchievesFormatter", 
    "BRProgressionLockButtonDecorator", 
    "BRProgressionSystemMessageFormatter", 
    "IBattleRoyaleController", 
    "LOOTBOX_TOKEN_PREFIX", 
    "MessageData", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "absolute_import", 
    "backport", 
    "deepcopy", 
    "dependency", 
    "g_settings", 
    "text_styles", 
    "viewvalues"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BRProgressionAchievesFormatter__BATTLE_PASS_TEMPLATE", 
    "_BRProgressionAchievesFormatter__LOOTBOX_TEMPLATE", 
    "_BRProgressionAchievesFormatter__STPCOIN_TEMPLATE", 
    "_BULLET", 
    "_SEPARATOR", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BRProgressionLockButtonDecorator__update", 
    "_BRProgressionLockButtonDecorator__updateEntityButtons", 
    "_brProgressionController", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator", 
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
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/notification/decorators.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRProgressionSystemMessageFormatter__BATTLE_ROYALE_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__ST_PATRICK_TEMPLATE", 
    "_BRProgressionSystemMessageFormatter__battleRoyaleController", 
    "_format", 
    "_formatSingleStageCompletion", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._formatSingleStageCompletion

- Kind: method
- Signature: (self, message, stageInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "stageInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/messenger/formatters/service_channel.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController"
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_royale.messenger.formatters.service_channel.MessageData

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

### battle_royale.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData", 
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

### battle_royale.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData", 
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

### battle_royale.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData", 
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

### battle_royale.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.messenger.formatters.service_channel.MessageData"
}

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter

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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter", 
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

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.messenger.formatters.service_channel.viewvalues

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

- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__update (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._BRProgressionLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator._make (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator.clear (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionLockButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter._formatSingleStageCompletion (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.BRProgressionSystemMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → battle_royale.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- battle_royale.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- battle_royale.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- battle_royale.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:26Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
