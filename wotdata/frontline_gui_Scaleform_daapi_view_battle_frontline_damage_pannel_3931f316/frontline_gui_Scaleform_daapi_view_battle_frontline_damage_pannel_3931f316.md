# frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:54Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DamagePanel", 
    "FrontlineDamagePanel", 
    "FrontlineDamagePanelMeta", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting

- Kind: method
- Signature: (self, tag, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources

- Kind: method
- Signature: (self, stunID, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker

- Kind: method
- Signature: (self, berserkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff

- Kind: method
- Signature: (self, buffName, isActive, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff

- Kind: method
- Signature: (self, debuffInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData

- Kind: method
- Signature: (self, entityName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FrontlineDamagePanel__setGeneralBonus", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel", 
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setGeneralBonusS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:54Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 57 relationships.
