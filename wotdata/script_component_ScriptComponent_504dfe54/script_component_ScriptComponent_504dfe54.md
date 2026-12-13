# script_component.ScriptComponent runtime API

- Module: script_component.ScriptComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:48Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### script_component.ScriptComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Avatar", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "ScriptComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isPlayerAvatar", 
    "logging", 
    "nextTick"
  ]
}

### script_component.ScriptComponent.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### script_component.ScriptComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.IBattleSessionProvider"
}

### script_component.ScriptComponent.ScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### script_component.ScriptComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent.ScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent.ScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent.ScriptComponent.onEnterWorld

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent.ScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "script_component.ScriptComponent.ScriptComponent"
}

### script_component.ScriptComponent._logger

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

### script_component.ScriptComponent.g_playerEvents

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

### script_component.ScriptComponent.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### script_component.ScriptComponent.nextTick

- Kind: function
- Signature: (func)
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

- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.start (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_METHOD → script_component.ScriptComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — DECLARES_PROPERTY → script_component.ScriptComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- script_component.ScriptComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- script_component.ScriptComponent.ScriptComponent — DECLARES_METHOD → script_component.ScriptComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent — DECLARES_METHOD → script_component.ScriptComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent — DECLARES_METHOD → script_component.ScriptComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent — DECLARES_METHOD → script_component.ScriptComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent — DECLARES_METHOD → script_component.ScriptComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- script_component.ScriptComponent.ScriptComponent — DECLARES_PROPERTY → script_component.ScriptComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- script_component.ScriptComponent.ScriptComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- script_component.ScriptComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- script_component.ScriptComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- script_component.ScriptComponent — IMPORTS → Avatar (Runtime module namespace reference)
- script_component.ScriptComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- script_component.ScriptComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- script_component.ScriptComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:48Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 49 relationships.
