# last_stand.gui.scaleform.daapi.view.battle.damage_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.damage_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:26Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.damage_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DamagePanel", 
    "INVALIDATE_OP", 
    "LSDamagePanel", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_DamagePanel__CREW_BUFF_PLAYER_ID", 
    "_DamagePanel__changeVehicleSetting", 
    "_DamagePanel__getControllingVehicle", 
    "_DamagePanel__getStunDuration", 
    "_DamagePanel__onObserverVehicleChanged", 
    "_DamagePanel__onReplayPaused", 
    "_DamagePanel__onSettingsChanged", 
    "_DamagePanel__onVehicleControlling", 
    "_DamagePanel__onVehicleRemoved", 
    "_DamagePanel__setupAnimationPlayers", 
    "_DamagePanel__setupDevicesStates", 
    "_DamagePanel__updateMaxHealth", 
    "_DamagePanel__updateStunAnimations", 
    "_DamagePanel__updateStunSources", 
    "_changeSpeedoType", 
    "_dispose", 
    "_getConcurrentStatusManager", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_setAutoRotation", 
    "_switching", 
    "_updateAllySupport", 
    "_updateAoeInspire", 
    "_updateBerserker", 
    "_updateCrewBuff", 
    "_updateCrewDeactivated", 
    "_updateDebuff", 
    "_updateDestroyed", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateInspire", 
    "_updatePlayerInfo", 
    "_updateRepairPoint", 
    "_updateRepairTimesState", 
    "_updateRepairingDevice", 
    "_updateStun", 
    "_updateThunderStrike", 
    "clickToDeviceIcon", 
    "clickToFireIcon", 
    "clickToStunTimer", 
    "clickToTankmanIcon", 
    "getTooltipData", 
    "hideStatusImmediate", 
    "sessionProvider", 
    "settingsCore", 
    "showAll", 
    "updateVehicleParams", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta", 
    "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting

- Kind: method
- Signature: (self, tag, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources

- Kind: method
- Signature: (self, stunID, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker

- Kind: method
- Signature: (self, berserkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff

- Kind: method
- Signature: (self, buffName, isActive, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff

- Kind: method
- Signature: (self, debuffInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData

- Kind: method
- Signature: (self, entityName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:26Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
