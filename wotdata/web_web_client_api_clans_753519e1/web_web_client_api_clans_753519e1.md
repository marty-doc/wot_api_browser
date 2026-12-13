# web.web_client_api.clans runtime API

- Module: web.web_client_api.clans
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:12Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### web.web_client_api.clans

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ClansWebApi", 
    "IClanNotificationController", 
    "IWebController", 
    "MutualFriendsFindCriteria", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "g_clanCache", 
    "getStatuses", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.clans.ClansWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClansWebApi__notificationCtrl", 
    "_ClansWebApi__webCtrl", 
    "friendsStatus", 
    "getClanInfo", 
    "getHandlers", 
    "getNewsCounters", 
    "membersOnline", 
    "membersStatus", 
    "setNewsCounter", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.clans.ClansWebApi.friendsStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.getClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.getNewsCounters

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.membersOnline

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.membersStatus

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.ClansWebApi.setNewsCounter

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.ClansWebApi"
}

### web.web_client_api.clans.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.clans.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

### web.web_client_api.clans.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

### web.web_client_api.clans.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IClanNotificationController"
}

### web.web_client_api.clans.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.clans.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.IWebController"
}

### web.web_client_api.clans.MutualFriendsFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.FriendsFindCriteria"
  ]
}

### web.web_client_api.clans.MutualFriendsFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.clans.MutualFriendsFindCriteria"
}

### web.web_client_api.clans.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.clans.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### web.web_client_api.clans.getStatuses

- Kind: function
- Signature: (users)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.clans.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.clans.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.friendsStatus (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.getClanInfo (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.getNewsCounters (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.membersOnline (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.membersStatus (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — DECLARES_METHOD → web.web_client_api.clans.ClansWebApi.setNewsCounter (Runtime class dictionary)
- web.web_client_api.clans.ClansWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.clans.IClanNotificationController — DECLARES_METHOD → web.web_client_api.clans.IClanNotificationController.getCounters (Runtime class dictionary)
- web.web_client_api.clans.IClanNotificationController — DECLARES_METHOD → web.web_client_api.clans.IClanNotificationController.resetCounters (Runtime class dictionary)
- web.web_client_api.clans.IClanNotificationController — DECLARES_METHOD → web.web_client_api.clans.IClanNotificationController.setCounters (Runtime class dictionary)
- web.web_client_api.clans.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.addListener (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.changeState (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.fini (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getAccessTokenData (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getAccountProfile (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getClanCommonData (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getClanDbID (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getClanDossier (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getLimits (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getStateID (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.getWebRequester (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.init (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.invalidate (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.isAvailable (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.isEnabled (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.isLoggedOn (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.login (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.onStateUpdated (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.removeListener (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.requestUsers (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.resyncLogin (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.sendRequest (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.start (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.stop (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_METHOD → web.web_client_api.clans.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- web.web_client_api.clans.IWebController — DECLARES_PROPERTY → web.web_client_api.clans.IWebController.isStarted (Runtime property descriptor)
- web.web_client_api.clans.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.clans.MutualFriendsFindCriteria — DECLARES_METHOD → web.web_client_api.clans.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- web.web_client_api.clans.MutualFriendsFindCriteria — INHERITS → messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- web.web_client_api.clans.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.clans — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- web.web_client_api.clans — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:12Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 45 relationships.
