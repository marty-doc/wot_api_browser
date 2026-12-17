# web.web_client_api.battle_royale runtime API

- Module: web.web_client_api.battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:28Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### web.web_client_api.battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleRoyaleSeasonAchievements", 
    "BattleRoyaleWebApi", 
    "CloseWindowWebApi", 
    "ContextMenuWebApi", 
    "FrontLineWebApi", 
    "HangarSoundWebApi", 
    "IBattleRoyaleController", 
    "IItemsCache", 
    "NotificationWebApi", 
    "OpenTabWebApi", 
    "OpenWindowWebApi", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "QuestsWebApi", 
    "RequestWebApi", 
    "ShopWebApi", 
    "SoundStateWebApi", 
    "SoundWebApi", 
    "UtilWebApi", 
    "VehiclesWebApi", 
    "W2CSchema", 
    "absolute_import", 
    "createBattleRoyaleWebHanlders", 
    "dependency", 
    "listvalues", 
    "namedtuple", 
    "time_utils", 
    "w2c", 
    "w2capi", 
    "webApiCollection"
  ]
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleRoyaleSeasonAchievements(season_id, episode_id, battle_count, kill_count, top1)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "battle_count", 
    "episode_id", 
    "kill_count", 
    "season_id", 
    "top1"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements", 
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

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleRoyaleSeasonAchievements object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements", 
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

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleRoyaleSeasonAchievements object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements", 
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

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.battle_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.episode_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.kill_count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.season_id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

### web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.top1

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements"
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleWebApi__battleRoyale", 
    "_BattleRoyaleWebApi__getSeasonAchievements", 
    "_BattleRoyaleWebApi__getSeasons", 
    "_BattleRoyaleWebApi__itemsCache", 
    "_BattleRoyaleWebApi__validateSeasonData", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "getSeasonAchievements", 
    "handleGetCalendarInfo", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasonAchievements

- Kind: method
- Signature: (self, achievements, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievements", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/battle_royale/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/battle_royale/__init__.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__validateSeasonData

- Kind: method
- Signature: (self, seasonID, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seasonID", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/battle_royale/__init__.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi.getSeasonAchievements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.BattleRoyaleWebApi.handleGetCalendarInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.BattleRoyaleWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.CloseWindowWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.CloseWindowWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.CloseWindowWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.ContextMenuWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.menu.UserMenuWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.ContextMenuWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.ContextMenuWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.FrontLineWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontLineWebApi__epicController", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "handleGetCalendarInfo", 
    "handleGetPlayerDiscount", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.battle_royale.FrontLineWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.FrontLineWebApi.handleGetCalendarInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.FrontLineWebApi.handleGetPlayerDiscount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.FrontLineWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_royale.HangarSoundWebApi._hangarSoundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.HangarSoundWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.IBattleRoyaleController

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

### web.web_client_api.battle_royale.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController"
}

### web.web_client_api.battle_royale.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.battle_royale.IItemsCache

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

### web.web_client_api.battle_royale.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

### web.web_client_api.battle_royale.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache", 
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

### web.web_client_api.battle_royale.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache", 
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

### web.web_client_api.battle_royale.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

### web.web_client_api.battle_royale.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache", 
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

### web.web_client_api.battle_royale.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.IItemsCache", 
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

### web.web_client_api.battle_royale.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.battle_royale.IItemsCache"
}

### web.web_client_api.battle_royale.NotificationWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.notification.NotificationWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.NotificationWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.NotificationWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.OpenTabWebApi.addTabIdCallback

- Kind: method
- Signature: (cls, tabId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.OpenTabWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.OpenTabWebApi.last_stand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.OpenTabWebApi.open_bundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.OpenTabWebApi.resource_well

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.OpenWindowWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin", 
    "web.web_client_api.ui.clan.ClanWindowWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileWindowWebApiMixin", 
    "web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleSellWebApiMixin", 
    "web.web_client_api.ui.hangar.HangarWindowsWebApiMixin", 
    "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin", 
    "web.web_client_api.ui.manual.ManualPageWebApiMixin", 
    "web.web_client_api.ui.chat.ChatWebApiMixin", 
    "web.web_client_api.ui.squad.SquadWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin", 
    "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
    "web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin", 
    "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin", 
    "web.web_client_api.ui.dialogs.DialogsWebApiMixin", 
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin", 
    "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi"
  ]
}

### web.web_client_api.battle_royale.OpenWindowWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.OpenWindowWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Kind: method
- Signature: (discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "discount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/exchange/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.QuestsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "_eventsCache", 
    "_marathonsCtrl", 
    "getHandlers", 
    "handleGetQuests", 
    "handleGetQuestsOld", 
    "handleGetStep", 
    "handleGetTokens", 
    "requestQuestDescr", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.battle_royale.QuestsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.QuestsWebApi.handleGetQuests

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.QuestsWebApi.handleGetQuestsOld

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.QuestsWebApi.handleGetStep

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.QuestsWebApi.handleGetTokens

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.QuestsWebApi.requestQuestDescr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.QuestsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.RequestWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.RequestWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.RequestWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.ShopWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.ShopWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.ShopWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_royale.SoundStateWebApi._soundStateFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.SoundStateWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.SoundStateWebApi.setSoundState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.SoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ENTER_EXIT_SOUND_MAPPING", 
    "_soundFini", 
    "getHandlers", 
    "sound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_royale.SoundWebApi._soundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.SoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.SoundWebApi.sound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.SoundWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.UtilWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.UtilWebApi._utilFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.UtilWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

### web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Kind: method
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/vehicles/__init__.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi.dismountVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi.setVehicleEnhancement

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi.vehicleInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.VehiclesWebApi.vehicleParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_royale.VehiclesWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.battle_royale.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.battle_royale.createBattleRoyaleWebHanlders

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
    "filename": "scripts/client/web/web_client_api/battle_royale/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.listvalues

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
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.namedtuple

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

### web.web_client_api.battle_royale.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.battle_royale.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._asdict (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._make (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements._replace (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_PROPERTY → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.battle_count (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_PROPERTY → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.episode_id (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_PROPERTY → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.kill_count (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_PROPERTY → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.season_id (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — DECLARES_PROPERTY → web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements.top1 (Runtime property descriptor)
- web.web_client_api.battle_royale.BattleRoyaleSeasonAchievements — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasonAchievements (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__getSeasons (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi._BattleRoyaleWebApi__validateSeasonData (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi.getSeasonAchievements (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.BattleRoyaleWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.battle_royale.BattleRoyaleWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.CloseWindowWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.CloseWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.CloseWindowWebApi — INHERITS → web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ContextMenuWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.ContextMenuWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.ContextMenuWebApi — INHERITS → web.web_client_api.ui.menu.UserMenuWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.FrontLineWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.FrontLineWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.battle_royale.FrontLineWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.FrontLineWebApi.handleGetPlayerDiscount (Runtime class dictionary)
- web.web_client_api.battle_royale.FrontLineWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- web.web_client_api.battle_royale.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.HangarSoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- web.web_client_api.battle_royale.HangarSoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.fightClick (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getModeState (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getQuests (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getStats (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isActive (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.battle_royale.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- web.web_client_api.battle_royale.IBattleRoyaleController — DECLARES_PROPERTY → web.web_client_api.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- web.web_client_api.battle_royale.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.battle_royale.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_METHOD → web.web_client_api.battle_royale.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_METHOD → web.web_client_api.battle_royale.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_METHOD → web.web_client_api.battle_royale.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_METHOD → web.web_client_api.battle_royale.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_PROPERTY → web.web_client_api.battle_royale.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_PROPERTY → web.web_client_api.battle_royale.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache — DECLARES_PROPERTY → web.web_client_api.battle_royale.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.battle_royale.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.battle_royale.NotificationWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.NotificationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.NotificationWebApi — INHERITS → web.web_client_api.ui.notification.NotificationWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenTabWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenTabWebApi.last_stand (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenTabWebApi.open_bundle (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenTabWebApi.resource_well (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.OpenWindowWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.boosters.BoostersWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.chat.ChatWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.clan.ClanWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.dialogs.DialogsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.hangar.HangarWindowsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.manual.ManualPageWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.premium.PremiumViewsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.profile.ProfileWindowWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.squad.SquadWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.tankman.OpenTankmanWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.OpenWindowWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleSellWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.battle_royale.PersonalExchangeRatesDiscountsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.handleGetStep (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- web.web_client_api.battle_royale.QuestsWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.RequestWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.RequestWebApi — INHERITS → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.ShopWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.ShopWebApi — INHERITS → web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundStateWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundStateWebApi.setSoundState (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundStateWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.SoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundWebApi._soundFini (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.SoundWebApi.sound (Runtime class dictionary)
- web.web_client_api.battle_royale.SoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.UtilWebApi._utilFini (Runtime class dictionary)
- web.web_client_api.battle_royale.UtilWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.UtilWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.UtilWebApi — INHERITS → web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.UtilWebApi — INHERITS → web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — DECLARES_METHOD → web.web_client_api.battle_royale.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- web.web_client_api.battle_royale.VehiclesWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_royale.VehiclesWebApi — INHERITS → web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- web.web_client_api.battle_royale.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.battle_royale — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.battle_royale — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:28Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 171 relationships.
