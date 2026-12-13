# messenger.gui.Scaleform.channels.bw_chat2.factories runtime API

- Module: messenger.gui.Scaleform.channels.bw_chat2.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:10Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.channels.bw_chat2.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_CHANNEL", 
    "BattleControllersFactory", 
    "CHAT_TYPE", 
    "ChannelsStorage", 
    "GFChannelController", 
    "IBattleSessionProvider", 
    "IControllerFactory", 
    "LobbyControllersFactory", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_TYPE", 
    "absolute_import", 
    "battle_controllers", 
    "collectBattleChanelController", 
    "dependency", 
    "find_criteria", 
    "guiType", 
    "lobby_controllers", 
    "registerBattleChanelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.CHAT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_GFChannelController__addMessageToView", 
    "_GFChannelController__formatText", 
    "_GFChannelController__notifyViews", 
    "_addListeners", 
    "_broadcast", 
    "_fireInitEvent", 
    "_getChat", 
    "_onConnectStateChanged", 
    "_removeListeners", 
    "addMessage", 
    "addToSubscribedList", 
    "canSendMessage", 
    "clear", 
    "deactivate", 
    "fireInitEvent", 
    "getChannel", 
    "getClientID", 
    "getHistory", 
    "getSubscribedViews", 
    "proto", 
    "removeFromSubscribedList", 
    "removeView", 
    "sendCommand", 
    "sendMessage", 
    "setHistory"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__formatText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__notifyViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._broadcast

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._getChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._onConnectStateChanged

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addToSubscribedList

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.canSendMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.fireInitEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getSubscribedViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeFromSubscribedList

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.setHistory

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider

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

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "channelsStorage", 
    "factory", 
    "init"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.factory

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor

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

### messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.collectBattleChanelController

- Kind: function
- Signature: (battleChanelType, guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.guiType

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.channels.bw_chat2.factories.registerBattleChanelController

- Kind: function
- Signature: (guiType, battleChanelType, controller)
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

- messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.BattleControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.CHAT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__addMessageToView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__formatText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._GFChannelController__notifyViews (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._getChat (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._onConnectStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.addToSubscribedList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getClientID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.getSubscribedViews (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeFromSubscribedList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.GFChannelController — INHERITS → messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — DECLARES_PROPERTY → messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.IControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.factory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory.init (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.LobbyControllersFactory — INHERITS → messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor — DECLARES_METHOD → messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.factories.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.factories — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2.battle_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories — IMPORTS → messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers (Runtime module namespace reference)
- messenger.gui.Scaleform.channels.bw_chat2.factories — IMPORTS → messenger.proto.bw_chat2.find_criteria (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:10Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 90 relationships.
