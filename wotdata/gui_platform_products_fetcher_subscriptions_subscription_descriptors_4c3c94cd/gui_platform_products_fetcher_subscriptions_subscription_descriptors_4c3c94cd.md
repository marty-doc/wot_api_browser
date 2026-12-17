# gui.platform.products_fetcher.subscriptions.subscription_descriptors runtime API

- Module: gui.platform.products_fetcher.subscriptions.subscription_descriptors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:26Z
- Symbols: 229
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.subscriptions.subscription_descriptors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IConnectionManager", 
    "IEventsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IWotPlusController", 
    "PrimeGamingDescriptor", 
    "ProductDescriptor", 
    "SubscriptionDescriptor", 
    "SubscriptionTypeEnum", 
    "TYPE_CHECKING", 
    "WotPlusDescriptor", 
    "WotPlusProDescriptor", 
    "WotPlusState", 
    "WotPlusTier", 
    "WotSubscriptionStateEnum", 
    "WotTierEnum", 
    "dependency"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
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
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache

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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext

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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext", 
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

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrimeGamingDescriptor__PRIME_GAMING_FILTER_STR", 
    "_PrimeGamingDescriptor__eventsCache", 
    "_PrimeGamingDescriptor__offersProvider", 
    "_PrimeGamingDescriptor__twitchFilterFunc", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "getPrimeGamingQuest", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getPrimeGamingQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.hasDepotRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isRewardsClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "STOREFRONT_NAMESPACE", 
    "_getFromMetadata", 
    "_getFromParams", 
    "_getImageURL", 
    "claimURL", 
    "description", 
    "destroy", 
    "extendData", 
    "isDescriptorFull", 
    "largeImageURL", 
    "mediumImageURL", 
    "metadata", 
    "name", 
    "productCode", 
    "productID", 
    "productUrl", 
    "shortDescription", 
    "smallImageURL"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromMetadata

- Kind: method
- Signature: (self, valueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getImageURL

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.claimURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.extendData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/product_descriptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.isDescriptorFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.largeImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.mediumImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productCode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.smallImageURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_connectionMgr", 
    "_getEvents", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.hasDepotRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isRewardsClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTERNALSUBSCRIPTION", 
    "WOTPROSUBSCRIPTION", 
    "WOTSUBSCRIPTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SUBSCRIPTION_TYPE_TO_TIER", 
    "_WOT_PLUS_COMMON_STATE_TO_UI", 
    "_WOT_PLUS_TIER_TO_UI", 
    "_wotPlusCtrl", 
    "expirationTime", 
    "state", 
    "tier", 
    "tierForUi", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tierForUi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CORE", 
    "NONE", 
    "PRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager.url (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.clear (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCompensation (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getGroups (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getItemAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getRentAction (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.start (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.stop (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.isStarted (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.prefetcher (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.questsProgress (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache.waitForSync (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.start (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.stop (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.update (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.getPrimeGamingQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.PrimeGamingDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromMetadata (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getFromParams (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor._getImageURL (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.destroy (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.extendData (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.claimURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.description (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.isDescriptorFull (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.largeImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.mediumImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.metadata (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.name (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productCode (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productID (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.productUrl (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.shortDescription (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor.smallImageURL (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.ProductDescriptor — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.state (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tier (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.tierForUi (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusProDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotSubscriptionStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotTierEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscription_descriptors — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:26Z | runtime_introspection | Read-only REPL inventory: 229 symbols and 228 relationships.
