# messenger.proto.interfaces runtime API

- Module: messenger.proto.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:25Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### messenger.proto.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "IBattleCommandFactory", 
    "IChatError", 
    "IChatMessage", 
    "IEntityFindCriteria", 
    "IProtoLimits", 
    "IProtoPlugin", 
    "IProtoSettings", 
    "ISearchHandler", 
    "ISearchProcessor", 
    "IUnitCommandFactory", 
    "IUserSearchLimits", 
    "IVOIPChatController", 
    "IVOIPChatProvider", 
    "absolute_import", 
    "typing"
  ]
}

### messenger.proto.interfaces.IBattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IBattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IBattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IBattleCommandFactory"
}

### messenger.proto.interfaces.IChatError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getTitle", 
    "isModal"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### messenger.proto.interfaces.IChatError.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IChatError"
}

### messenger.proto.interfaces.IChatError.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IChatError"
}

### messenger.proto.interfaces.IChatMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IChatMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IChatMessage"
}

### messenger.proto.interfaces.IEntityFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IEntityFindCriteria.filter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IEntityFindCriteria"
}

### messenger.proto.interfaces.IProtoLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IProtoLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

### messenger.proto.interfaces.IProtoLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

### messenger.proto.interfaces.IProtoLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoLimits"
}

### messenger.proto.interfaces.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoPlugin"
}

### messenger.proto.interfaces.IProtoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IProtoSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

### messenger.proto.interfaces.IProtoSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

### messenger.proto.interfaces.IProtoSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IProtoSettings"
}

### messenger.proto.interfaces.ISearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.ISearchHandler.onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

### messenger.proto.interfaces.ISearchHandler.onSearchComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

### messenger.proto.interfaces.ISearchHandler.onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchHandler"
}

### messenger.proto.interfaces.ISearchProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addHandler", 
    "find", 
    "getSearchResultLimit", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.ISearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

### messenger.proto.interfaces.ISearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

### messenger.proto.interfaces.ISearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

### messenger.proto.interfaces.ISearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.ISearchProcessor"
}

### messenger.proto.interfaces.IUnitCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IUserSearchLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IUserSearchLimits.getMaxResultSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IUserSearchLimits"
}

### messenger.proto.interfaces.IUserSearchLimits.getRequestCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IUserSearchLimits"
}

### messenger.proto.interfaces.IVOIPChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IVOIPChatController.enableCurrentChannel

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.invalidateInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.isCurrentChannelEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.isPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.isVivox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.requestCaptureDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatController"
}

### messenger.proto.interfaces.IVOIPChatProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getChannelParams", 
    "logVivoxLogin", 
    "requestCredentials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.interfaces.IVOIPChatProvider.getChannelParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

### messenger.proto.interfaces.IVOIPChatProvider.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

### messenger.proto.interfaces.IVOIPChatProvider.requestCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.interfaces.IVOIPChatProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.interfaces.IBattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.interfaces.IBattleCommandFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IChatError — DECLARES_METHOD → messenger.proto.interfaces.IChatError.getTitle (Runtime class dictionary)
- messenger.proto.interfaces.IChatError — DECLARES_METHOD → messenger.proto.interfaces.IChatError.isModal (Runtime class dictionary)
- messenger.proto.interfaces.IChatError — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.interfaces.IChatMessage — DECLARES_METHOD → messenger.proto.interfaces.IChatMessage.getMessage (Runtime class dictionary)
- messenger.proto.interfaces.IChatMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IEntityFindCriteria — DECLARES_METHOD → messenger.proto.interfaces.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.interfaces.IEntityFindCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoLimits — DECLARES_METHOD → messenger.proto.interfaces.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits — DECLARES_METHOD → messenger.proto.interfaces.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits — DECLARES_METHOD → messenger.proto.interfaces.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.interfaces.IProtoLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — DECLARES_METHOD → messenger.proto.interfaces.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.interfaces.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IProtoSettings — DECLARES_METHOD → messenger.proto.interfaces.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings — DECLARES_METHOD → messenger.proto.interfaces.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings — DECLARES_METHOD → messenger.proto.interfaces.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.interfaces.IProtoSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.ISearchHandler — DECLARES_METHOD → messenger.proto.interfaces.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler — DECLARES_METHOD → messenger.proto.interfaces.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler — DECLARES_METHOD → messenger.proto.interfaces.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.proto.interfaces.ISearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.ISearchProcessor — DECLARES_METHOD → messenger.proto.interfaces.ISearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor — DECLARES_METHOD → messenger.proto.interfaces.ISearchProcessor.find (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor — DECLARES_METHOD → messenger.proto.interfaces.ISearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor — DECLARES_METHOD → messenger.proto.interfaces.ISearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.interfaces.ISearchProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IUnitCommandFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IUserSearchLimits — DECLARES_METHOD → messenger.proto.interfaces.IUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.interfaces.IUserSearchLimits — DECLARES_METHOD → messenger.proto.interfaces.IUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.interfaces.IUserSearchLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.start (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatController.stop (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatController — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider — DECLARES_METHOD → messenger.proto.interfaces.IVOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.interfaces.IVOIPChatProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:25Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
