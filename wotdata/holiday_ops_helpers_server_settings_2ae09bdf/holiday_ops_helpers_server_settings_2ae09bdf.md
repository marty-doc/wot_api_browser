# holiday_ops.helpers.server_settings runtime API

- Module: holiday_ops.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:31Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BattleBonusesConfig", 
    "BattleBonusesConsts", 
    "CelebrityConfig", 
    "CelebrityConsts", 
    "Event", 
    "EventManager", 
    "GeneralConfig", 
    "GeneralConsts", 
    "GiftMachineConfig", 
    "GiftMachineConsts", 
    "GuestsQuestsConfig", 
    "GuestsQuestsConsts", 
    "HO_CONFIG_NAME", 
    "HolidayOpsServerSettings", 
    "ILobbyContext", 
    "MarketplaceConfig", 
    "MarketplaceConsts", 
    "MasteryChallengeRewardConfig", 
    "MasteryChallengeRewardConsts", 
    "ObjectsConfig", 
    "ObjectsConsts", 
    "PiggyBankConfig", 
    "PiggyBankConsts", 
    "ResourceCollectingConfig", 
    "ResourceCollectingConsts", 
    "SackOwnerConfig", 
    "SackOwnerConsts", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "getBonusesByType", 
    "getBonusesChoiceByType", 
    "getCurrencyBonuses", 
    "getDependencies", 
    "getXPBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesByType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesChoiceByType

- Kind: method
- Signature: (self, bonusType, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "choiceID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getCurrencyBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getXPBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.BattleBonusesConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.CelebrityConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_config", 
    "getQuestCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.CelebrityConfig.getQuestCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.CelebrityConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/celebrity_config.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.CelebrityConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### holiday_ops.helpers.server_settings.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.EventManager"
}

### holiday_ops.helpers.server_settings.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "calculateAtmosphereLevel", 
    "calculateInitialValueByReceived", 
    "calculateLevelByPoints", 
    "calculateReceivedValueByInitial", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereProgress", 
    "getEventEndTime", 
    "getEventStartTime", 
    "getFriendServiceEnabled", 
    "getFriendServiceRequestDelay", 
    "getHangarNameRerollToken", 
    "getHangarNameSetToken", 
    "getMaxLevelLimit", 
    "getMaxNameDescriptionID", 
    "getMaxNameTitleID", 
    "getRandomNameIDs", 
    "getResourceConverterCoefficients", 
    "getSurpriseToken", 
    "getTokenExpiryTime", 
    "makeHangarNameMask", 
    "parseHangarNameMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.GeneralConfig.calculateAtmosphereLevel

- Kind: method
- Signature: (self, atmPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "atmPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.calculateInitialValueByReceived

- Kind: method
- Signature: (self, receivedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "receivedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.calculateLevelByPoints

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.calculateReceivedValueByInitial

- Kind: method
- Signature: (self, initialValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereLevelLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereProgress

- Kind: method
- Signature: (self, totalPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getEventEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getEventStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceRequestDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameRerollToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameSetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxLevelLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameDescriptionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameTitleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getRandomNameIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getResourceConverterCoefficients

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getSurpriseToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.getTokenExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.makeHangarNameMask

- Kind: method
- Signature: (titleID, descriptionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "titleID", 
      "descriptionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConfig.parseHangarNameMask

- Kind: method
- Signature: (hangarNameMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hangarNameMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/general_config.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GeneralConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.GiftMachineConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "checkDependencies", 
    "getCoinID", 
    "getCoinPrice", 
    "getCoinType", 
    "getDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.GiftMachineConfig.checkDependencies

- Kind: method
- Signature: (self, currencyLevel, tokensCountGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currencyLevel", 
      "tokensCountGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GiftMachineConfig.getDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GiftMachineConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GIFT_MACHINE_COIN_ID", 
    "GIFT_MACHINE_COIN_PRICE", 
    "GIFT_MACHINE_COIN_TYPE", 
    "GIFT_MACHINE_DEPENDENCIES", 
    "LEVEL_DEPENDENCY", 
    "TOKENS_DEPENDENCY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.GuestsQuestsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_config", 
    "getCompletedQuestsByGuest", 
    "getQuestsByGuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.GuestsQuestsConfig.getCompletedQuestsByGuest

- Kind: method
- Signature: (self, guestName, lastCompletedQuestIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GuestsQuestsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestName", 
      "lastCompletedQuestIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GuestsQuestsConfig.getQuestsByGuest

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.GuestsQuestsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.GuestsQuestsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GUESTS", 
    "QUEST", 
    "QUEST_BONUS", 
    "QUEST_DEPENDENCIES", 
    "QUEST_ID", 
    "QUEST_PRICE", 
    "QUEST_REWARDS", 
    "TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.HO_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HolidayOpsServerSettings__getHOConfig", 
    "_HolidayOpsServerSettings__lobbyContext", 
    "_HolidayOpsServerSettings__onServerSettingsChanged", 
    "_HolidayOpsServerSettings__setInitialValues", 
    "_HolidayOpsServerSettings__update", 
    "fini", 
    "getBattleBonusConfig", 
    "getCelebrityConfig", 
    "getGeneralConfig", 
    "getGiftMachineConfig", 
    "getGuestsQuestsConfig", 
    "getMarketplaceConfig", 
    "getMasteryChallengeRewardConfig", 
    "getObjectsConfig", 
    "getPiggyBank", 
    "getResourceCollectingConfig", 
    "getSackOwnerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig

- Kind: method
- Signature: (self, configName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getBattleBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getCelebrityConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGiftMachineConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGuestsQuestsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMarketplaceConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMasteryChallengeRewardConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getObjectsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getPiggyBank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getResourceCollectingConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getSackOwnerConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/server_settings.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

### holiday_ops.helpers.server_settings.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

### holiday_ops.helpers.server_settings.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_config", 
    "getCategory", 
    "getCategoryByID", 
    "getCategoryByName", 
    "getCategoryItem", 
    "getCategoryItems", 
    "getCategoryNameByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategory

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByID

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByName

- Kind: method
- Signature: (self, categoryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItem

- Kind: method
- Signature: (self, categoryID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "categoryID", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItems

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryNameByID

- Kind: method
- Signature: (self, categoryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/marketplace_config.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MarketplaceConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_config", 
    "getPrice", 
    "isPurchasable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.isPurchasable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PRICE", 
    "PURCHASABLE", 
    "REWARD_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ObjectsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getObjectByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ObjectsConfig.getObjectByID

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ObjectsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/objects_config.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ObjectsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIG_NAME", 
    "OBJECTS", 
    "OBJECT_LEVELS", 
    "OBJECT_LEVEL_ID", 
    "OBJECT_LEVEL_POINTS", 
    "OBJECT_LEVEL_PRICE", 
    "OBJECT_LEVEL_TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.PiggyBankConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_config", 
    "getItemByIndex", 
    "getItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.PiggyBankConfig.getItemByIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.PiggyBankConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/piggy_bank_config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.PiggyBankConfig.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.PiggyBankConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/piggy_bank_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.PiggyBankConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIG_NAME", 
    "DEPENDENCIES", 
    "ID", 
    "ITEM", 
    "ITEMS", 
    "REWARDS", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCollectingDescriptorByIndex", 
    "getCollectingDescriptors", 
    "getCollectingNotifyTimeout", 
    "getFriendResources", 
    "getNextCollectingDescriptor", 
    "getNoFriendsNotifyTimeout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptorByIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingNotifyTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNextCollectingDescriptor

- Kind: method
- Signature: (self, activeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNoFriendsNotifyTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/resource_collecting_config.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.ResourceCollectingConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COLLECTINGS", 
    "COLLECTING_ID", 
    "CONFIG_NAME", 
    "COOLDOWN", 
    "FRIEND_RESOURCES", 
    "NOTIFY_NO_FRIENDS_TIMEOUT", 
    "NOTIFY_TIMEOUT", 
    "RESOURCES", 
    "RESOURCES_COLLECTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.SackOwnerConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_config", 
    "_getLevelOrNone", 
    "getLevelBonuses", 
    "getLevelLootboxCategory", 
    "getLevelPrice", 
    "getLevelToys", 
    "getLevels", 
    "getTokenName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.SackOwnerConfig._getLevelOrNone

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelBonuses

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelLootboxCategory

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelPrice

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelToys

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConfig.getTokenName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/sack_owner_config.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.server_settings.SackOwnerConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "LEVEL", 
    "LEVELS", 
    "LEVEL_BONUSES", 
    "LEVEL_LOOTBOX", 
    "LEVEL_PRICE", 
    "LEVEL_TOY", 
    "LEVEL_TOYS", 
    "LEVEL_TOY_ID", 
    "LEVEL_TOY_SLOT_ID", 
    "TOKEN_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.helpers.server_settings.BattleBonusesConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesByType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesChoiceByType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.BattleBonusesConfig.getCurrencyBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.BattleBonusesConfig.getDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.BattleBonusesConfig.getXPBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.BattleBonusesConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.CelebrityConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.CelebrityConfig.getQuestCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.CelebrityConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.CelebrityConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.EventManager — DECLARES_METHOD → holiday_ops.helpers.server_settings.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.server_settings.EventManager — DECLARES_METHOD → holiday_ops.helpers.server_settings.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.server_settings.EventManager — DECLARES_PROPERTY → holiday_ops.helpers.server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.server_settings.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.Event — DECLARES_METHOD → holiday_ops.helpers.server_settings.Event.clear (Runtime class dictionary)
- holiday_ops.helpers.server_settings.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GeneralConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GiftMachineConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GiftMachineConfig.checkDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GiftMachineConfig.getDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GiftMachineConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GuestsQuestsConfig.getCompletedQuestsByGuest (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.GuestsQuestsConfig.getQuestsByGuest (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GuestsQuestsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__update (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.fini (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getBattleBonusConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getCelebrityConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGeneralConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGiftMachineConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMarketplaceConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMasteryChallengeRewardConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getObjectsConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getPiggyBank (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getResourceCollectingConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — DECLARES_METHOD → holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getSackOwnerConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.helpers.server_settings.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.helpers.server_settings.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategory (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItem (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItems (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryNameByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MarketplaceConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.getPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.isPurchasable (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ObjectsConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ObjectsConfig.getObjectByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ObjectsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ObjectsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.PiggyBankConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.PiggyBankConfig.getItemByIndex (Runtime class dictionary)
- holiday_ops.helpers.server_settings.PiggyBankConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.PiggyBankConfig.getItems (Runtime class dictionary)
- holiday_ops.helpers.server_settings.PiggyBankConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.PiggyBankConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptorByIndex (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptors (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingNotifyTimeout (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getFriendResources (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNextCollectingDescriptor (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNoFriendsNotifyTimeout (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ResourceCollectingConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig._getLevelOrNone (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelLootboxCategory (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelToys (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getLevels (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — DECLARES_METHOD → holiday_ops.helpers.server_settings.SackOwnerConfig.getTokenName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.SackOwnerConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.server_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.server_settings — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:31Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 140 relationships.
