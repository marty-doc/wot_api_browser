# gui.game_control.vehicle_playlists_controller runtime API

- Module: gui.game_control.vehicle_playlists_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:55Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.game_control.vehicle_playlists_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Event", 
    "FileLocalCache", 
    "IVehiclePlaylistsController", 
    "PLAY_LIST_SCHEMA", 
    "VehiclePlaylist", 
    "VehiclePlaylistsController", 
    "_CurrentlyBeingModifiedData", 
    "_VehiclePlaylistsCache", 
    "_logger", 
    "absolute_import", 
    "g_playerEvents", 
    "getPlayerDatabaseID", 
    "iteritems", 
    "json", 
    "logging", 
    "os", 
    "typing", 
    "uuid", 
    "vehPlaylistsConfigSchema"
  ]
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.FileLocalCache"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylist

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_VehiclePlaylistsController__dispose", 
    "_VehiclePlaylistsController__onConfigModelUpdated", 
    "_VehiclePlaylistsController__setEnabledFeature", 
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "fini", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDisconnected", 
    "onLobbyStarted", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IVehiclePlaylistsController"
  ]
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__setEnabledFeature

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController"
}

### gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData"
}

### gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclePlaylistsCache__SPACE", 
    "_VehiclePlaylistsCache__VERSION", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache"
}

### gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache"
}

### gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache"
}

### gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache"
}

### gui.game_control.vehicle_playlists_controller._logger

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

### gui.game_control.vehicle_playlists_controller.g_playerEvents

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

### gui.game_control.vehicle_playlists_controller.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.vehicle_playlists_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache._getCache (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache._onRead (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache._setCache (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache.clear (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache.read (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.FileLocalCache.write (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.game_control.vehicle_playlists_controller.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__dispose (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController._VehiclePlaylistsController__setEnabledFeature (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.fini (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.onDisconnected (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_PROPERTY → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — DECLARES_PROPERTY → gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IVehiclePlaylistsController (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller.VehiclePlaylist — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData.clear (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller._CurrentlyBeingModifiedData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache._getCache (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache._setCache (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache.clear (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache — DECLARES_METHOD → gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache.write (Runtime class dictionary)
- gui.game_control.vehicle_playlists_controller._VehiclePlaylistsCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.vehicle_playlists_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.vehicle_playlists_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.vehicle_playlists_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.vehicle_playlists_controller — IMPORTS → json (Runtime module namespace reference)
- gui.game_control.vehicle_playlists_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.vehicle_playlists_controller — IMPORTS → os (Runtime module namespace reference)
- gui.game_control.vehicle_playlists_controller — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.vehicle_playlists_controller — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:55Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 66 relationships.
