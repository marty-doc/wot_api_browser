# account_helpers.DossierCache runtime API

- Module: account_helpers.DossierCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:12Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### account_helpers.DossierCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "DOSSIER_TYPE", 
    "DossierCache", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SyncController", 
    "absolute_import", 
    "base64compat", 
    "events", 
    "os", 
    "pickle", 
    "unicode_from_utf8", 
    "viewvalues"
  ]
}

### account_helpers.DossierCache.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### account_helpers.DossierCache.DossierCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_DossierCache__get", 
    "_DossierCache__getNextSyncID", 
    "_DossierCache__onGetResponse", 
    "_DossierCache__onSyncComplete", 
    "_DossierCache__onSyncResponse", 
    "_DossierCache__readCache", 
    "_DossierCache__sendSyncRequest", 
    "_DossierCache__writeCache", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resynchronize", 
    "setAccount", 
    "synchronize", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.DossierCache.DossierCache._DossierCache__get

- Kind: method
- Signature: (self, getterFromCache, default, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "getterFromCache", 
      "default", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__getNextSyncID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__onGetResponse

- Kind: method
- Signature: (self, resultID, getterFromCache, default, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "getterFromCache", 
      "default", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__onSyncComplete

- Kind: method
- Signature: (self, syncID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "resultID", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__readCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__sendSyncRequest

- Kind: method
- Signature: (self, syncID, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache._DossierCache__writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossierType", 
      "ownerID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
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
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.resynchronize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullResync"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.synchronize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.DossierCache.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.DossierCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/DossierCache.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.DossierCache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.DossierCache.SyncController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.DossierCache.SyncController._SyncController__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.SyncController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "syncID", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.SyncController._SyncController__onSyncStreamComplete

- Kind: method
- Signature: (self, syncID, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.SyncController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.SyncController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.SyncController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.SyncController.request

- Kind: method
- Signature: (self, syncID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.DossierCache.SyncController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.events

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

### account_helpers.DossierCache.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "unicodeNormalForm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "NFKC"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.DossierCache.viewvalues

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

- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__get (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__getNextSyncID (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__onGetResponse (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__onSyncComplete (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__onSyncResponse (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__readCache (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__sendSyncRequest (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache._DossierCache__writeCache (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.get (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.getCache (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.resynchronize (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.setAccount (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.synchronize (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — DECLARES_METHOD → account_helpers.DossierCache.DossierCache.waitForSync (Runtime class dictionary)
- account_helpers.DossierCache.DossierCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.DossierCache.SyncController — DECLARES_METHOD → account_helpers.DossierCache.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.DossierCache.SyncController — DECLARES_METHOD → account_helpers.DossierCache.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.DossierCache.SyncController — DECLARES_METHOD → account_helpers.DossierCache.SyncController.destroy (Runtime class dictionary)
- account_helpers.DossierCache.SyncController — DECLARES_METHOD → account_helpers.DossierCache.SyncController.request (Runtime class dictionary)
- account_helpers.DossierCache.SyncController — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.DossierCache — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- account_helpers.DossierCache — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.DossierCache — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.DossierCache — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- account_helpers.DossierCache — IMPORTS → os (Runtime module namespace reference)
- account_helpers.DossierCache — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:12Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
