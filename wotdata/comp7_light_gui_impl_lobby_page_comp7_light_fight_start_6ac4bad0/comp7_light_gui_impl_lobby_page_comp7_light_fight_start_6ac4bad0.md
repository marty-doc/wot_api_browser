# comp7_light.gui.impl.lobby.page.comp7_light_fight_start runtime API

- Module: comp7_light.gui.impl.lobby.page.comp7_light_fight_start
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:45Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightFightStartPresenter", 
    "FightStartPresenter", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightFightStartPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.lobby.page.fight_start.FightStartPresenter"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__createTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onFightButtonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.Comp7LightFightStartPresenter — INHERITS → gui.impl.lobby.page.fight_start.FightStartPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.FightStartPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_fight_start — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:45Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
