# helpers.EdgeDetectColorController runtime API

- Module: helpers.EdgeDetectColorController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:21Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### helpers.EdgeDetectColorController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "EdgeDetectColorController", 
    "ISettingsCore", 
    "Math", 
    "PlayerAccount", 
    "_DEFAULT_OVERLAY_COLOR", 
    "_OVERLAY_PATTERN_KEYS", 
    "_OVERLAY_SOLID_KEYS", 
    "_OVERLAY_TARGET_INDEXES", 
    "absolute_import", 
    "dependency", 
    "g_instance", 
    "g_playerEvents"
  ]
}

### helpers.EdgeDetectColorController.EdgeDetectColorController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EdgeDetectColorController__changeColor", 
    "_EdgeDetectColorController__onAccountShowGUI", 
    "_EdgeDetectColorController__readColors", 
    "_EdgeDetectColorController__readOverlayColors", 
    "create", 
    "destroy", 
    "settingsCore", 
    "updateColors"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__changeColor

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__readColors

- Kind: method
- Signature: (self, colors, cType, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "colors", 
      "cType", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__readOverlayColors

- Kind: method
- Signature: (self, out, common, cType, overlayType, keys, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "out", 
      "common", 
      "cType", 
      "overlayType", 
      "keys", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.EdgeDetectColorController.updateColors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.EdgeDetectColorController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EdgeDetectColorController.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EdgeDetectColorController.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore"
}

### helpers.EdgeDetectColorController.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore"
}

### helpers.EdgeDetectColorController.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore"
}

### helpers.EdgeDetectColorController.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore"
}

### helpers.EdgeDetectColorController.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore"
}

### helpers.EdgeDetectColorController.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 169, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__cancelCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "doCmdMethod", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "int_", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "int4", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "arr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "intArr", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount"
}

### helpers.EdgeDetectColorController.PlayerAccount._subscribeForStream

- Kind: method
- Signature: (self, requestID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "repDict", 
      "diffDict", 
      "key", 
      "syncMode", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "accountPropName", 
      "diffDict", 
      "key", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "triggerEvents", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boosterId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branches", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fragmentTypeCD", 
      "requestedCount", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "restrType", 
      "banPeriod", 
      "reason", 
      "isBan", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doActionsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mapGeometryID", 
      "vehCompDescr", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "gameplaysMask", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1048575", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "needTamkman", 
      "tmanNation", 
      "tmanInnation", 
      "roleID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "0", 
      "0", 
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intArr", 
      "strArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "violatorKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clanDBID", 
      "clanName", 
      "clanAbbrev", 
      "clanMotto", 
      "clanDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dbID", 
      "name", 
      "clanDBID", 
      "clanAbbrev", 
      "prebattleID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "streamID", 
      "desc", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "enable", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVoipChannels", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "comment", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isOpened", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roundLength", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "comment", 
      "bonusType", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "2"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "isOpened", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "clusterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "groupA", 
      "groupB", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "force", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenas"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chosenGifts", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "giftID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/func_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodieID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "prbType", 
      "sort_key", 
      "idle", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prbType", 
      "idle", 
      "creatorMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "intArg1", 
      "intArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullResync"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notificationID", 
      "purge", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "enhancementID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "language"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offerID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ribbon", 
      "background", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filename", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleName", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.PlayerAccount.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EdgeDetectColorController.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finPassword", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EdgeDetectColorController.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_EdgeDetectColorController__colors", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "helpers.EdgeDetectColorController.EdgeDetectColorController"
}

### helpers.EdgeDetectColorController.g_playerEvents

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__changeColor (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__onAccountShowGUI (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__readColors (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController._EdgeDetectColorController__readOverlayColors (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController.create (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController.destroy (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — DECLARES_METHOD → helpers.EdgeDetectColorController.EdgeDetectColorController.updateColors (Runtime class dictionary)
- helpers.EdgeDetectColorController.EdgeDetectColorController — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.applySetting (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.applySettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.applyStorages (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.clear (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.clearStorages (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.confirmChanges (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.fini (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.getSetting (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.init (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.packSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.previewSetting (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.revertSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_METHOD → helpers.EdgeDetectColorController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_PROPERTY → helpers.EdgeDetectColorController.ISettingsCore.interfaceScale (Runtime property descriptor)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_PROPERTY → helpers.EdgeDetectColorController.ISettingsCore.isReady (Runtime property descriptor)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_PROPERTY → helpers.EdgeDetectColorController.ISettingsCore.options (Runtime property descriptor)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_PROPERTY → helpers.EdgeDetectColorController.ISettingsCore.serverSettings (Runtime property descriptor)
- helpers.EdgeDetectColorController.ISettingsCore — DECLARES_PROPERTY → helpers.EdgeDetectColorController.ISettingsCore.storages (Runtime property descriptor)
- helpers.EdgeDetectColorController.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__cancelCommands (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__doCmd (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._PlayerAccount__getRequestID (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt2 (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt2Str (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt3 (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt3Str (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdInt4 (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdIntArr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdIntArrStrArr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdIntStr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdIntStrArr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdNoArgs (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdStr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._doCmdStrArr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._initTimeCorrection (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._subscribeForStream (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._synchronizeCacheDict (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._synchronizeCacheSimpleValue (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._synchronizeEventNotifications (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._synchronizeServerSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount._update (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.activateClanBooster (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.activateGoodie (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.activatePersonalMissionsSeason (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.addBlueprintFragment (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.addCrewBooks (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.addEquipment (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.banUnbanUser (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.changeEventEnqueueData (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.createArenaFromQueue (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.deactivateClanBoosters (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueEventBattles (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueMapbox (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueMapsTraininig (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueRandom (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueRanked (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dequeueWinback (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.dismountEnhancement (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.doActions (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueEventBattles (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueMapbox (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueMapsTraininig (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueRandom (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueRanked (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.enqueueWinback (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.exchangeBlueprintsSale (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.flushArenaRelations (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.getPersonalMissionReward (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.getPersonalMissionsQuestRewards (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.getServerSettings (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.getUnpackedEventsData (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.handleKeyEvent (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.isInBattleQueue (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.logUXEvents (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.logXMPPEvents (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.makeDenunciation (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.messenger_onActionByServer_chat2 (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.objectsSelectionEnabled (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onArenaCreated (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onArenaJoinFailure (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onBecomeNonPlayer (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onBecomePlayer (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onCenterIsLongDisconnected (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onClanInfoReceived (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onCmdResponse (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onCmdResponseExt (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onDequeued (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onEnqueueFailure (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onEnqueued (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onGlobalMapReply (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onGlobalMapUpdate (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onIGRTypeChanged (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onKickedFromArena (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onKickedFromPrebattle (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onKickedFromQueue (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onKickedFromServer (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onPrebattleJoinFailure (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onPrebattleJoined (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onPrebattleLeft (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onSendPrebattleInvites (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onStreamComplete (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onTokenReceived (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserError (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserResultsSet (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitBrowserResultsUpdate (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitCallOk (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitError (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitNotify (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.onUnitUpdate (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.pausePersonalMissions (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.pawnFreeAwardList (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_acceptInvite (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_assign (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_assignGroup (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeArena (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeArenaVoip (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeComment (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeGameplaysMask (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeOpenStatus (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_changeRoundLength (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_createDev (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_createTraining (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_declineInvite (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_join (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_kick (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_leave (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_notReady (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_ready (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_sendInvites (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_swapGroupsWithinTeam (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_swapTeams (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_swapTeamsWithinGroup (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_teamNotReady (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.prb_teamReady (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.processInvitations (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveActiveArenas (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveConversionResults (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveMultipleOfferGifts (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveNotification (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveOfferGift (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receivePrebattleRoster (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receivePrebattles (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveQueueInfo (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.receiveServerStats (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.reloadShop (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.removeEquipment (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.removeGoodie (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestAccountDossier (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPlayerClanInfo (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPlayerGlobalRating (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPlayerInfo (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPlayersGlobalRating (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPrebattleRoster (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPrebattles (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestPrebattlesByName (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestQueueInfo (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestServerStats (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestSingleToken (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestToken (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestVehicleDossier (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.requestWGMBalanceInfo (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.resetPersonalMissions (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.resyncDossiers (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.runQuest (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.selectPersonalMissions (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.sendNotificationReply (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.setEnhancement (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.setLanguage (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.setOfferBannerSeen (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.setServiceRecordCustomizations (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.showGUI (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.startWatchingReplay (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.submitPlayerSatisfactionRating (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.targetBlur (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.targetFocus (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.unlockPostProgressionTree (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.update (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.updatePrebattle (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_METHOD → helpers.EdgeDetectColorController.PlayerAccount.verifyFinPassword (Runtime class dictionary)
- helpers.EdgeDetectColorController.PlayerAccount — DECLARES_PROPERTY → helpers.EdgeDetectColorController.PlayerAccount._prbEntity (Runtime property descriptor)
- helpers.EdgeDetectColorController.PlayerAccount — INHERITS → BigWorld.Entity (Runtime class __bases__)
- helpers.EdgeDetectColorController.PlayerAccount — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- helpers.EdgeDetectColorController — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- helpers.EdgeDetectColorController — EXPOSES_RUNTIME_INSTANCE → helpers.EdgeDetectColorController.EdgeDetectColorController (Instance found in module global namespace)
- helpers.EdgeDetectColorController — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.EdgeDetectColorController — IMPORTS → Math (Runtime module namespace reference)
- helpers.EdgeDetectColorController — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:21Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 202 relationships.
