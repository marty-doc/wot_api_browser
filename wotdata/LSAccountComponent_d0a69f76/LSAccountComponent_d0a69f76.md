# LSAccountComponent runtime API

- Module: LSAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:51Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### LSAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_LS_ARTEFACT_OPEN", 
    "CMD_LS_BUY_BUNDLE", 
    "CMD_LS_LOCK_TOKEN", 
    "CMD_LS_UNLOCK_TOKEN", 
    "DIFFICULTY_TOKEN_TO_LEVEL", 
    "IConnectionManager", 
    "LSAccountComponent", 
    "LSInfoSessionCache", 
    "absolute_import", 
    "clearNewStatusUnlockLevel", 
    "dependency", 
    "events", 
    "last_stand_constants", 
    "synchronizeDicts"
  ]
}

### LSAccountComponent.BaseAccountExtensionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### LSAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

### LSAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

### LSAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.BaseAccountExtensionComponent"
}

### LSAccountComponent.CMD_LS_ARTEFACT_OPEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSAccountComponent.CMD_LS_BUY_BUNDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSAccountComponent.CMD_LS_LOCK_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### LSAccountComponent.CMD_LS_UNLOCK_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### LSAccountComponent.DIFFICULTY_TOKEN_TO_LEVEL

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### LSAccountComponent.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### LSAccountComponent.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.IConnectionManager"
}

### LSAccountComponent.LSAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "buyBundle", 
    "curDay", 
    "dequeueBattle", 
    "enqueueBattle", 
    "lockToken", 
    "openArtefact", 
    "unlockToken", 
    "vehicleDailyCompleted"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### LSAccountComponent.LSAccountComponent.buyBundle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.curDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.dequeueBattle

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.enqueueBattle

- Kind: method
- Signature: (self, queueType, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.lockToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.openArtefact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.unlockToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSAccountComponent.vehicleDailyCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSAccountComponent.LSAccountComponent"
}

### LSAccountComponent.LSInfoSessionCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DATA_KEY", 
    "_LSInfoSessionCache__deleteInstance", 
    "_onClientSynchronize", 
    "cache", 
    "curDay", 
    "init", 
    "vehicleDailyCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSAccountComponent.LSInfoSessionCache._LSInfoSessionCache__deleteInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

### LSAccountComponent.LSInfoSessionCache._onClientSynchronize

- Kind: method
- Signature: (cls, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

### LSAccountComponent.LSInfoSessionCache.curDay

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

### LSAccountComponent.LSInfoSessionCache.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

### LSAccountComponent.LSInfoSessionCache.vehicleDailyCompleted

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSAccountComponent.LSInfoSessionCache"
}

### LSAccountComponent.clearNewStatusUnlockLevel

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSAccountComponent.events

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

### LSAccountComponent.synchronizeDicts

- Kind: function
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

- LSAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → LSAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- LSAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → LSAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- LSAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → LSAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- LSAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.disconnect (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.initiateConnection (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.isConnected (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.isDisconnected (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.isStandalone (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.setLastLogin (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_METHOD → LSAccountComponent.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.areaID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.availableHosts (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.connectionMethod (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.databaseID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.lastLoginName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.loginName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.peripheryID (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.serverUserName (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — DECLARES_PROPERTY → LSAccountComponent.IConnectionManager.url (Runtime property descriptor)
- LSAccountComponent.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.buyBundle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.dequeueBattle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.enqueueBattle (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.lockToken (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.openArtefact (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_METHOD → LSAccountComponent.LSAccountComponent.unlockToken (Runtime class dictionary)
- LSAccountComponent.LSAccountComponent — DECLARES_PROPERTY → LSAccountComponent.LSAccountComponent.curDay (Runtime property descriptor)
- LSAccountComponent.LSAccountComponent — DECLARES_PROPERTY → LSAccountComponent.LSAccountComponent.vehicleDailyCompleted (Runtime property descriptor)
- LSAccountComponent.LSAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- LSAccountComponent.LSInfoSessionCache — DECLARES_METHOD → LSAccountComponent.LSInfoSessionCache._LSInfoSessionCache__deleteInstance (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache — DECLARES_METHOD → LSAccountComponent.LSInfoSessionCache._onClientSynchronize (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache — DECLARES_METHOD → LSAccountComponent.LSInfoSessionCache.curDay (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache — DECLARES_METHOD → LSAccountComponent.LSInfoSessionCache.init (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache — DECLARES_METHOD → LSAccountComponent.LSInfoSessionCache.vehicleDailyCompleted (Runtime class dictionary)
- LSAccountComponent.LSInfoSessionCache — INHERITS → __builtin__.object (Runtime class __bases__)
- LSAccountComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSAccountComponent — IMPORTS → AccountCommands (Runtime module namespace reference)
- LSAccountComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- LSAccountComponent — IMPORTS → last_stand_common.last_stand_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:51Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 46 relationships.
