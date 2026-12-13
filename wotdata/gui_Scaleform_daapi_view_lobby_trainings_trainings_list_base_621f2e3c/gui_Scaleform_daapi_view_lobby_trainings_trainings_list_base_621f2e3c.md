# gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base runtime API

- Module: gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:09Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ArenaType", 
    "EVENT_BUS_SCOPE", 
    "ICONS_SIZES", 
    "ILegacyListener", 
    "ILobbyContext", 
    "LeavePrbAction", 
    "LobbySubView", 
    "LobbySubViewEnv", 
    "OBSERVERS_BONUS_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "R", 
    "SFViewLoadParams", 
    "TRAININGS_SOUND_SPACE", 
    "TrainingFormMeta", 
    "TrainingsListBase", 
    "VIEW_ALIAS", 
    "Waiting", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getArenaFullName", 
    "getArenaImage", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TRAININGS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInfoS", 
    "as_setListS", 
    "createTrainingRequest", 
    "joinTrainingRequest", 
    "onEscape", 
    "onLeave"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setInfoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setListS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.createTrainingRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.joinTrainingRequest

- Kind: method
- Signature: (self, id, prbClusterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingsListBase__doLeave", 
    "_TrainingsListBase__setViewData", 
    "_createTrainingRoom", 
    "_dispose", 
    "_getViewData", 
    "_lobbyContext", 
    "_populate", 
    "onEscape", 
    "onLeave", 
    "onLegacyListReceived", 
    "onWindowMinimize", 
    "sendData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__setViewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._createTrainingRoom

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._getViewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLegacyListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.sendData

- Kind: method
- Signature: (self, listData, playersTotal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.getArenaFullName

- Kind: function
- Signature: (arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.getArenaImage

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

- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.as_setListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.createTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.joinTrainingRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta.onLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingFormMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._TrainingsListBase__setViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._createTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._getViewData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onLegacyListReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase.sendData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — INHERITS → gui.Scaleform.daapi.view.meta.TrainingFormMeta.TrainingFormMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.TrainingsListBase — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:09Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 102 relationships.
