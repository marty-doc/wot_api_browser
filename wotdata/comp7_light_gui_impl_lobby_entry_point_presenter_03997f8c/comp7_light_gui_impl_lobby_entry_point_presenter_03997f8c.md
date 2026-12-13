# comp7_light.gui.impl.lobby.entry_point_presenter runtime API

- Module: comp7_light.gui.impl.lobby.entry_point_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:44Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.entry_point_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Comp7LightOverlapCtrlMixin", 
    "EntryPointModel", 
    "EntryPointPresenter", 
    "IComp7LightController", 
    "IComp7LightProgressionController", 
    "IGlobalListener", 
    "LeaderboardRewardTooltipView", 
    "ProgressionState", 
    "R", 
    "State", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getPrevUmgProgressionPointsSeen", 
    "getUmgEntryPointSeen", 
    "markUmgEntryPointSeen", 
    "setUmgProgressionPointsSeen", 
    "showComp7LightProgressionView"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getCurProgressPoints", 
    "getCurrentStage", 
    "getIsEntryPointAnimationSeen", 
    "getPointsForLevel", 
    "getPrevProgressPoints", 
    "getState", 
    "onAnimationEnd", 
    "onEntryPointAnimationSeen", 
    "onOpenProgression", 
    "setCurProgressPoints", 
    "setCurrentStage", 
    "setIsEntryPointAnimationSeen", 
    "setPointsForLevel", 
    "setPrevProgressPoints", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurProgressPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevProgressPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurProgressPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPointsForLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevProgressPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntryPointPresenter__comp7LightController", 
    "_EntryPointPresenter__comp7LightProgressionController", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController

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

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_LeaderboardRewardTooltipView__comp7LightController", 
    "_LeaderboardRewardTooltipView__state", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "INPROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "INPROGRESS", 
    "SIMPLIFIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7_light.gui.impl.lobby.entry_point_presenter.getPrevUmgProgressionPointsSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.entry_point_presenter.getUmgEntryPointSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.entry_point_presenter.markUmgEntryPointSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.entry_point_presenter.setUmgProgressionPointsSeen

- Kind: function
- Signature: (curPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.entry_point_presenter.showComp7LightProgressionView

- Kind: function
- Signature: ()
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

- comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.Comp7LightOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurProgressPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentStage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPointsForLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevProgressPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.getState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurProgressPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentStage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPointsForLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevProgressPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel.setState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.LeaderboardRewardTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.State — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.entry_point_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.entry_point_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:44Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 107 relationships.
