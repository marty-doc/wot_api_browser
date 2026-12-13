# gui.promo.promo_logger runtime API

- Module: gui.promo.promo_logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:07Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### gui.promo.promo_logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "ILobbyContext", 
    "IPromoLogger", 
    "IWebController", 
    "Int32IDGenerator", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "PromoLogSubjectType", 
    "PromoLogger", 
    "PromoSendActionLogCtx", 
    "_getPlayerDatabaseID", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "getLanguageCode", 
    "isPlayerAccount", 
    "listitems", 
    "logging", 
    "partial", 
    "time_utils"
  ]
}

### gui.promo.promo_logger.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.promo.promo_logger.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

### gui.promo.promo_logger.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.promo.promo_logger.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

### gui.promo.promo_logger.IPromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.promo.promo_logger.IPromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

### gui.promo.promo_logger.IPromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

### gui.promo.promo_logger.IPromoLogger.logAction

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

### gui.promo.promo_logger.IPromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

### gui.promo.promo_logger.IWebController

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

### gui.promo.promo_logger.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

### gui.promo.promo_logger.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.promo.promo_logger.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.Int32IDGenerator"
}

### gui.promo.promo_logger.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.Int32IDGenerator"
}

### gui.promo.promo_logger.PromoLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.promo.promo_logger.PromoLogSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.promo.promo_logger.PromoLogSubjectType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "INDEX", 
    "PROMO_SCREEN", 
    "PROMO_SCREEN_OR_INDEX", 
    "TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.promo.promo_logger.PromoLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PromoLogger__ANSWER_WAITING_TIME", 
    "_PromoLogger__IDGenerator", 
    "_PromoLogger__PARAMS_MAP", 
    "_PromoLogger__TEASER_PARAMS_MAP", 
    "_PromoLogger__isEnabled", 
    "_PromoLogger__lobbyContext", 
    "_PromoLogger__packData", 
    "_PromoLogger__sendDelayed", 
    "_PromoLogger__webController", 
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "skeletons.gui.shared.promo.IPromoLogger"
  ]
}

### gui.promo.promo_logger.PromoLogger._PromoLogger__isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger._PromoLogger__packData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger._PromoLogger__sendDelayed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger.getLoggingFuture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger.logAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoLogger.logTeaserAction

- Kind: method
- Signature: (self, teaserData, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

### gui.promo.promo_logger.PromoSendActionLogCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getActionData", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.promo.promo_logger.PromoSendActionLogCtx.getActionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

### gui.promo.promo_logger.PromoSendActionLogCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

### gui.promo.promo_logger.PromoSendActionLogCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

### gui.promo.promo_logger.PromoSendActionLogCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

### gui.promo.promo_logger.PromoSendActionLogCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

### gui.promo.promo_logger._getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.promo.promo_logger._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.promo.promo_logger.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.promo.promo_logger.getLanguageCode

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.promo.promo_logger.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.promo.promo_logger.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.promo.promo_logger.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — DECLARES_METHOD → gui.promo.promo_logger.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.clear (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.update (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_METHOD → gui.promo.promo_logger.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext — DECLARES_PROPERTY → gui.promo.promo_logger.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.promo.promo_logger.ILobbyContext — DECLARES_PROPERTY → gui.promo.promo_logger.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.promo.promo_logger.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.IPromoLogger — DECLARES_METHOD → gui.promo.promo_logger.IPromoLogger.fini (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger — DECLARES_METHOD → gui.promo.promo_logger.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger — DECLARES_METHOD → gui.promo.promo_logger.IPromoLogger.logAction (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger — DECLARES_METHOD → gui.promo.promo_logger.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.addListener (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.changeState (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.fini (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getAccountProfile (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getClanCommonData (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getClanDbID (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getClanDossier (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getLimits (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getStateID (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.getWebRequester (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.init (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.invalidate (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.isAvailable (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.isEnabled (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.isLoggedOn (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.login (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.onStateUpdated (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.removeListener (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.requestUsers (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.resyncLogin (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.sendRequest (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.start (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.stop (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_METHOD → gui.promo.promo_logger.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.promo.promo_logger.IWebController — DECLARES_PROPERTY → gui.promo.promo_logger.IWebController.isStarted (Runtime property descriptor)
- gui.promo.promo_logger.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.Int32IDGenerator — DECLARES_METHOD → gui.promo.promo_logger.Int32IDGenerator.next (Runtime class dictionary)
- gui.promo.promo_logger.Int32IDGenerator — DECLARES_PROPERTY → gui.promo.promo_logger.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.promo.promo_logger.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogActions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogSourceType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogSubjectType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger._PromoLogger__isEnabled (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger._PromoLogger__packData (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger._PromoLogger__sendDelayed (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger.fini (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger.logAction (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — DECLARES_METHOD → gui.promo.promo_logger.PromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger — INHERITS → skeletons.gui.shared.promo.IPromoLogger (Runtime class __bases__)
- gui.promo.promo_logger.PromoSendActionLogCtx — DECLARES_METHOD → gui.promo.promo_logger.PromoSendActionLogCtx.getActionData (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx — DECLARES_METHOD → gui.promo.promo_logger.PromoSendActionLogCtx.getRequestType (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx — DECLARES_METHOD → gui.promo.promo_logger.PromoSendActionLogCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx — DECLARES_METHOD → gui.promo.promo_logger.PromoSendActionLogCtx.isCaching (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx — DECLARES_METHOD → gui.promo.promo_logger.PromoSendActionLogCtx.isClanSyncRequired (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.promo.promo_logger.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.promo.promo_logger — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.promo.promo_logger — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.promo.promo_logger — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.promo.promo_logger — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:07Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 100 relationships.
