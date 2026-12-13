# last_stand.gui.scaleform.daapi.view.battle.stats_exchange runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.stats_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:31Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicVehicleStatsComponent", 
    "IBattleSessionProvider", 
    "LSBattleStatisticDataControllerMeta", 
    "LSBiDirectionComposer", 
    "LSEnemySingleSideComposer", 
    "LSEnemySortedIDsComposer", 
    "LSKeys", 
    "LSSortKey", 
    "LSStatisticsDataController", 
    "LSTeamsCorrelationIDsComposer", 
    "LSTeamsSortedIDsComposer", 
    "LSVehicleInfoComponent", 
    "VEHICLE_BATTLE_TYPES_ORDER_INDICES", 
    "VehicleInfoSortKey", 
    "absolute_import", 
    "broker", 
    "cmp", 
    "createExchangeBroker", 
    "dependency", 
    "toUpper", 
    "vehicle"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommand", 
    "_chatCommandFlags", 
    "_frags", 
    "_spottedStatus", 
    "addStats", 
    "clear", 
    "get", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBiDirectionComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addItem", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.addItem

- Kind: method
- Signature: (self, _, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.compose

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer.addSortIDs

- Kind: method
- Signature: (self, isEnemy, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsCorrelationIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsSortedIDsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSVehicleInfoComponent__getVoiceChatConnected", 
    "_LSVehicleInfoComponent__sessionProvider", 
    "addVehicleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent._LSVehicleInfoComponent__getVoiceChatConnected

- Kind: method
- Signature: (cls, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent.addVehicleInfo

- Kind: method
- Signature: (self, vInfoVO, overrides)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.createExchangeBroker

- Kind: function
- Signature: (exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.toUpper

- Kind: function
- Signature: (string)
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

- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBattleStatisticDataControllerMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBiDirectionComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.addItem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.compose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer.addSortIDs (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getKeys (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getSortingKeys (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey._cmp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey — INHERITS → gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController — INHERITS → last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsCorrelationIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsSortedIDsComposer — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent._LSVehicleInfoComponent__getVoiceChatConnected (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey._cmp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:31Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 66 relationships.
