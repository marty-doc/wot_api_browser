# grinch_progression.gui.game_control.grinch_progression_controller runtime API

- Module: grinch_progression.gui.game_control.grinch_progression_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:04Z
- Symbols: 239
- Resources: 0

## Runtime symbols

### grinch_progression.gui.game_control.grinch_progression_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AccountSyncData", 
    "CLAIMABLE_REWARDS_SEEN_COUNT", 
    "CURRENT_CHAPTER", 
    "CallbackDelayer", 
    "ClaimStats", 
    "Configs", 
    "Event", 
    "GrinchCacheManager", 
    "GrinchProgressionController", 
    "IEventsCache", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_FIRST_ENTRY", 
    "ISystemMessages", 
    "OpenStepForChapter", 
    "PDATA_KEY", 
    "POINTS_SEEN_COUNT", 
    "PREVIOUS_POINTS_COUNT", 
    "ProgressionStates", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_playerEvents", 
    "getAvailableForClaimingSteps", 
    "getCompletedQuests", 
    "getServerUTCTime", 
    "getSettings", 
    "logging", 
    "namedtuple", 
    "noexcept", 
    "setCompletedQuests", 
    "setSettings", 
    "time_utils", 
    "typing"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.CLAIMABLE_REWARDS_SEEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.game_control.grinch_progression_controller.CURRENT_CHAPTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClaimStats(claimedPoints, claimedCount, nonClaimedPoints, nonClaimedCount)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "claimedCount", 
    "claimedPoints", 
    "nonClaimedCount", 
    "nonClaimedPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClaimStats object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClaimStats object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats"
}

### grinch_progression.gui.game_control.grinch_progression_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_PROGRESSION_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getProgression", 
    "isChapterStepClaimed", 
    "isStepClaimed", 
    "onDisconnected", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.getProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isChapterStepClaimed

- Kind: method
- Signature: (self, chapterDataInt, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterDataInt", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_GrinchProgressionController__anyChapterAvailable", 
    "_GrinchProgressionController__eventsCache", 
    "_GrinchProgressionController__getCurrentSeasonData", 
    "_GrinchProgressionController__grinchCtrl", 
    "_GrinchProgressionController__itemsCache", 
    "_GrinchProgressionController__lobbyContext", 
    "_GrinchProgressionController__onClientUpdated", 
    "_GrinchProgressionController__onServerSettingsChange", 
    "_GrinchProgressionController__onUpdatePrimeTime", 
    "_GrinchProgressionController__resetCompletedQuests", 
    "_GrinchProgressionController__setUpdateTimer", 
    "_GrinchProgressionController__systemMessages", 
    "_GrinchProgressionController__updateGrinchConfig", 
    "claimReward", 
    "enoughForClaimReward", 
    "fini", 
    "getActiveChapters", 
    "getChapterDates", 
    "getClaimStats", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentChapterData", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getMaxPointsForCurChapter", 
    "getNumberOfClaimableRewards", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isAnyRewardAvailable", 
    "isEnabled", 
    "isPostProgression", 
    "isStepClaimed", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "showClaimableRewards", 
    "token"
  ], 
  "bases": [
    "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__setUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.claimReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getActiveChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxPointsForCurChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getNumberOfClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isAnyRewardAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onLobbyInited

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.showClaimableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/game_control/grinch_progression_controller.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache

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

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext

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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext", 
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

### grinch_progression.gui.game_control.grinch_progression_controller.IS_FIRST_ENTRY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenStepForChapter__settingsCore", 
    "_OpenStepForChapter__systemMessages", 
    "_errorHandler", 
    "_getItemsForNotification", 
    "_request", 
    "_successHandler", 
    "c11n"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._getItemsForNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.game_control.grinch_progression_controller.POINTS_SEEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.game_control.grinch_progression_controller.PREVIOUS_POINTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "OFF_CHAPTER", 
    "RESUME", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.game_control.grinch_progression_controller._logger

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

### grinch_progression.gui.game_control.grinch_progression_controller.adisp_async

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

### grinch_progression.gui.game_control.grinch_progression_controller.adisp_process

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

### grinch_progression.gui.game_control.grinch_progression_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### grinch_progression.gui.game_control.grinch_progression_controller.getAvailableForClaimingSteps

- Kind: function
- Signature: (activeChaptersConfig, progression, tokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "activeChaptersConfig", 
      "progression", 
      "tokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/common/grinch_progression_common/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.getCompletedQuests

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
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.getSettings

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/GrinchProgressionAccountSettings.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.namedtuple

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

### grinch_progression.gui.game_control.grinch_progression_controller.noexcept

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.setCompletedQuests

- Kind: function
- Signature: (newSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "newSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.game_control.grinch_progression_controller.setSettings

- Kind: function
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/GrinchProgressionAccountSettings.py", 
    "first_line": 30, 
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

- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.destroy (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._asdict (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._make (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats._replace (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedCount (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.claimedPoints (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedCount (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats.nonClaimedPoints (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ClaimStats — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.getProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isChapterStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager.synchronize (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchCacheManager — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onClientUpdated (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__setUpdateTimer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.claimReward (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getActiveChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimStats (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentChapterData (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getMaxPointsForCurChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getNumberOfClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isAnyRewardAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isPostProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.onLobbyInited (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.showClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.GrinchProgressionController — INHERITS → grinch_progression.skeletons.game_controller.IGrinchProgressionController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.items (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.clear (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.update (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.init (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — DECLARES_PROPERTY → grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch_progression.gui.game_control.grinch_progression_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._errorHandler (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._getItemsForNotification (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._request (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter._successHandler (Runtime class dictionary)
- grinch_progression.gui.game_control.grinch_progression_controller.OpenStepForChapter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller.ProgressionStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.game_control.grinch_progression_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.game_control.grinch_progression_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → Event (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → logging (Runtime module namespace reference)
- grinch_progression.gui.game_control.grinch_progression_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:04Z | runtime_introspection | Read-only REPL inventory: 239 symbols and 228 relationships.
