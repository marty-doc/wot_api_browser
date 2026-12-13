# gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:30Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AllySortedIDsComposer", 
    "BiSortedIDsComposer", 
    "EnemySortedIDsComposer", 
    "IBattleSessionProvider", 
    "ICONS_SIZES", 
    "ISortedIDsComposer", 
    "MAX_GRADE_ID", 
    "PrestigeConstants", 
    "TeamsCorrelationIDsComposer", 
    "TeamsSortedIDsComposer", 
    "TotalStatsComposer", 
    "VehicleInfoComponent", 
    "VehicleStatsComponent", 
    "VehicleStatusComponent", 
    "VehiclesExchangeBlock", 
    "VehiclesSortedIDsComposer", 
    "absolute_import", 
    "broker", 
    "buildBadge", 
    "dependency", 
    "vos_collections"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.MAX_GRADE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GRADES_NUMBER", 
    "GRADE_MIN_LEVEL", 
    "MAX_GRADE_MARK_ID", 
    "PRESTIGE_MAX_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_stats", 
    "addTotalStats", 
    "clear", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleInfoComponent__sessionProvider", 
    "_data", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO, overrides)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_dogTag", 
    "_idsComposers", 
    "_statsComposers", 
    "_status", 
    "_vehicleID", 
    "addSortIDs", 
    "addTotalStats", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_idsComposers", 
    "_statsComposers", 
    "addSortIDs", 
    "addTotalStats", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs

- Kind: method
- Signature: (self, arenaDP, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "removeObserverIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.buildBadge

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

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:30Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 77 relationships.
