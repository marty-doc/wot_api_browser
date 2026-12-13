# gui.shared.denunciator runtime API

- Module: gui.shared.denunciator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:59Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### gui.shared.denunciator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleDenunciator", 
    "BigWorld", 
    "DENUNCIATIONS", 
    "DENUNCIATIONS_MAP", 
    "Denunciator", 
    "IBattleSessionProvider", 
    "IItemsCache", 
    "LOG_ERROR", 
    "LobbyDenunciator", 
    "MENU", 
    "MessengerEntry", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_settings", 
    "i18n"
  ]
}

### gui.shared.denunciator.BattleDenunciator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getArenaUniqueID", 
    "getDenunciationsLeft", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.shared.denunciator.Denunciator"
  ]
}

### gui.shared.denunciator.BattleDenunciator._getViolatorKind

- Kind: method
- Signature: (self, player, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

### gui.shared.denunciator.BattleDenunciator._makeNotification

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

### gui.shared.denunciator.BattleDenunciator.getArenaUniqueID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

### gui.shared.denunciator.BattleDenunciator.getDenunciationsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

### gui.shared.denunciator.DENUNCIATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "APPEAL", 
    "BOT", 
    "ENEMY_ORDER", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY", 
    "ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.denunciator.Denunciator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getDenunciationsLeft", 
    "isAppealsEnabled", 
    "isAppealsForTopicEnabled", 
    "makeAppeal", 
    "playerCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.denunciator.Denunciator._getViolatorKind

- Kind: method
- Signature: (self, player, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.Denunciator._makeNotification

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.Denunciator.getDenunciationsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.Denunciator.isAppealsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.Denunciator.isAppealsForTopicEnabled

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.Denunciator.makeAppeal

- Kind: method
- Signature: (self, violatorID, userName, topic, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

### gui.shared.denunciator.IBattleSessionProvider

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

### gui.shared.denunciator.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.shared.denunciator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

### gui.shared.denunciator.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.denunciator.LobbyDenunciator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getDenunciationsLeft", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.denunciator.Denunciator"
  ]
}

### gui.shared.denunciator.LobbyDenunciator._getViolatorKind

- Kind: method
- Signature: (self, player, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

### gui.shared.denunciator.LobbyDenunciator._makeNotification

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

### gui.shared.denunciator.LobbyDenunciator.getDenunciationsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

### gui.shared.denunciator.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.shared.denunciator.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MENU"
}

### gui.shared.denunciator.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.shared.denunciator.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.MessengerStorageDescriptor"
}

### gui.shared.denunciator.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### gui.shared.denunciator.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

### gui.shared.denunciator.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.shared.denunciator.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

### gui.shared.denunciator.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.denunciator.BattleDenunciator — DECLARES_METHOD → gui.shared.denunciator.BattleDenunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator — DECLARES_METHOD → gui.shared.denunciator.BattleDenunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator — DECLARES_METHOD → gui.shared.denunciator.BattleDenunciator.getArenaUniqueID (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator — DECLARES_METHOD → gui.shared.denunciator.BattleDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator — INHERITS → gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.shared.denunciator.DENUNCIATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator.isAppealsEnabled (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator.isAppealsForTopicEnabled (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — DECLARES_METHOD → gui.shared.denunciator.Denunciator.makeAppeal (Runtime class dictionary)
- gui.shared.denunciator.Denunciator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.start (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_METHOD → gui.shared.denunciator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.denunciator.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.IItemsCache — DECLARES_METHOD → gui.shared.denunciator.IItemsCache.fini (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache — DECLARES_METHOD → gui.shared.denunciator.IItemsCache.init (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache — DECLARES_METHOD → gui.shared.denunciator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache — DECLARES_METHOD → gui.shared.denunciator.IItemsCache.update (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache — DECLARES_PROPERTY → gui.shared.denunciator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache — DECLARES_PROPERTY → gui.shared.denunciator.IItemsCache.items (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache — DECLARES_PROPERTY → gui.shared.denunciator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.denunciator.LobbyDenunciator — DECLARES_METHOD → gui.shared.denunciator.LobbyDenunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator — DECLARES_METHOD → gui.shared.denunciator.LobbyDenunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator — DECLARES_METHOD → gui.shared.denunciator.LobbyDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator — INHERITS → gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.classesShort (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.contextmenu (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.datetime_months (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.denunciation (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.header_level (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.levels (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.levels_roman (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.nations (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.tank_params (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.denunciator.MENU — DECLARES_METHOD → gui.shared.denunciator.MENU.tankmen (Runtime class dictionary)
- gui.shared.denunciator.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.MessengerStorageDescriptor — DECLARES_METHOD → gui.shared.denunciator.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.shared.denunciator.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.clear (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.isBanned (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — DECLARES_METHOD → gui.shared.denunciator.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.denunciator.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.denunciator — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.denunciator — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.denunciator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.denunciator — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.denunciator — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:59Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 135 relationships.
