# last_stand.gui.impl.lobby.ls_helpers runtime API

- Module: last_stand.gui.impl.lobby.ls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:35Z
- Symbols: 408
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.ls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "ArtefactStates", 
    "AsyncReturn", 
    "BOOSTER_FACTOR_NAMES", 
    "BOOSTER_FACTOR_OPERATIONS", 
    "BonusItemViewModel", 
    "EventInfoModel", 
    "ILSArtefactsController", 
    "ILSController", 
    "ILSQuestsUICache", 
    "INF_DISPLAY_BONUSES", 
    "LSBonusesAwardsComposer", 
    "MAX_SKILLS_EFFICIENCY", 
    "PROMINENT_REWARD_TOOLTIP_ID", 
    "RewardPathViewModel", 
    "UseHeaderNavigationImpossible", 
    "Vehicle", 
    "absolute_import", 
    "bonuses_formatters", 
    "dependency", 
    "fillBaseBonusProperties", 
    "fillProminentBonus", 
    "fillRewardPathWidgetViewModel", 
    "fillRewards", 
    "fillRewardsForTooltips", 
    "forwardAsFuture", 
    "getArtefactState", 
    "getBonusPriority", 
    "getBoosterFactorsParam", 
    "getImgName", 
    "getLSMetaAwardFormatter", 
    "getLSVehicleStatus", 
    "getNiceNumberFormat", 
    "getQuestDescription", 
    "getQuestFinishTimeLeft", 
    "isCustomizationHangarDisabled", 
    "isQuestCompleted", 
    "platoon_helpers", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.AWARDS_SIZES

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

### last_stand.gui.impl.lobby.ls_helpers.ArtefactStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "INPROGRESS", 
    "NONE", 
    "OPEN", 
    "RECEIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_OPERATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADD", 
    "ADD_PERCENT", 
    "ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getLabel", 
    "getName", 
    "getOverlayType", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getValue", 
    "setIcon", 
    "setLabel", 
    "setName", 
    "setOverlayType", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/common/bonus_item_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "artefactID", 
      "isSkipQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController"
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController"
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_quests_ui_cache.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.INF_DISPLAY_BONUSES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer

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

### last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer", 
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

### last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer", 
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

### last_stand.gui.impl.lobby.ls_helpers.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.impl.lobby.ls_helpers.PROMINENT_REWARD_TOOLTIP_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDataAmount", 
    "getDataCollected", 
    "getIsCompleted", 
    "getTimeLeft", 
    "onClick", 
    "setCurrentProgress", 
    "setDataAmount", 
    "setDataCollected", 
    "setIsCompleted", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataCollected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataCollected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/reward_path_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.UseHeaderNavigationImpossible

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_confirmationHelper", 
    "_hide", 
    "_show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.Vehicle"
}

### last_stand.gui.impl.lobby.ls_helpers.fillBaseBonusProperties

- Kind: function
- Signature: (bonus, bonusModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "bonusModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.fillProminentBonus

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.fillRewardPathWidgetViewModel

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.fillRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonusRewards", 
      "bonusModels", 
      "maxBonuseInView", 
      "idGen", 
      "skipBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.fillRewardsForTooltips

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonusRewards", 
      "bonusModels", 
      "maxBonuseInView", 
      "skipBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getArtefactState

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getBonusPriority

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_artefacts_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getBoosterFactorsParam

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getImgName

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

### last_stand.gui.impl.lobby.ls_helpers.getLSMetaAwardFormatter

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

### last_stand.gui.impl.lobby.ls_helpers.getLSVehicleStatus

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getNiceNumberFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getQuestDescription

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.getQuestFinishTimeLeft

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.isCustomizationHangarDisabled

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.isQuestCompleted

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.ls_helpers.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.ls_helpers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- last_stand.gui.impl.lobby.ls_helpers.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ArtefactStates — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.BOOSTER_FACTOR_OPERATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setOverlayType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipContentId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setTooltipId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel.setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.BonusItemViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.LSBonusesAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataAmount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getDataCollected (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.getTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataAmount (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setDataCollected (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel.setTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.RewardPathViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.UseHeaderNavigationImpossible — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_METHOD → last_stand.gui.impl.lobby.ls_helpers.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.health (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.name (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.role (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.type (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — DECLARES_PROPERTY → last_stand.gui.impl.lobby.ls_helpers.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.impl.lobby.ls_helpers.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers — IMPORTS → last_stand.gui.impl.lobby.ls_helpers.bonuses_formatters (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers — IMPORTS → last_stand.gui.impl.lobby.ls_helpers.platoon_helpers (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:35Z | runtime_introspection | Read-only REPL inventory: 408 symbols and 389 relationships.
