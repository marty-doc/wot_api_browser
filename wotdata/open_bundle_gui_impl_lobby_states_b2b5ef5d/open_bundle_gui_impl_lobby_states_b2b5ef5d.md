# open_bundle.gui.impl.lobby.states runtime API

- Module: open_bundle.gui.impl.lobby.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:02Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "MainView", 
    "OpenBundleState", 
    "OverviewState", 
    "R", 
    "ScopeTemplates", 
    "StateFlags", 
    "StylePreviewState", 
    "SubScopeSubLayerState", 
    "VehicleHubState", 
    "ViewKey", 
    "absolute_import", 
    "backport", 
    "getTextResource", 
    "isIntroShown", 
    "registerStates", 
    "registerTransitions", 
    "showIntro", 
    "typing"
  ]
}

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### open_bundle.gui.impl.lobby.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.states.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__achievements", 
    "_MainView__calculateProbability", 
    "_MainView__customization", 
    "_MainView__fillBonuses", 
    "_MainView__fillCellBonusInfo", 
    "_MainView__fillCellCoordinates", 
    "_MainView__fillCells", 
    "_MainView__fillFixedReward", 
    "_MainView__fillMainInfo", 
    "_MainView__fillPrice", 
    "_MainView__getCellState", 
    "_MainView__getCurrentStep", 
    "_MainView__getNextStepNumber", 
    "_MainView__isEnoughMoney", 
    "_MainView__itemsCache", 
    "_MainView__lockSpoilerMessages", 
    "_MainView__makeNotificationLockKey", 
    "_MainView__onItemShown", 
    "_MainView__onSettingsChanged", 
    "_MainView__openBundle", 
    "_MainView__processNextStep", 
    "_MainView__selectVehicle", 
    "_MainView__setInterruption", 
    "_MainView__showPreview", 
    "_MainView__soundEventChecker", 
    "_MainView__unlockMessages", 
    "_MainView__unlockSpoilers", 
    "_MainView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__calculateProbability

- Kind: method
- Signature: (self, cellName, defaultProbability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillBonuses

- Kind: method
- Signature: (self, cellModel, cellBonusInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellBonusInfo

- Kind: method
- Signature: (self, cellModel, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellCoordinates

- Kind: method
- Signature: (self, cellModel, cell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillCells

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillFixedReward

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillMainInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__fillPrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__getCellState

- Kind: method
- Signature: (self, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__getCurrentStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__getNextStepNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__isEnoughMoney

- Kind: method
- Signature: (self, stepPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__lockSpoilerMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__onItemShown

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__processNextStep

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__selectVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__setInterruption

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__showPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__unlockMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__unlockSpoilers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._MainView__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView._onLoading

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.MainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.states.MainView"
}

### open_bundle.gui.impl.lobby.states.OpenBundleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### open_bundle.gui.impl.lobby.states.OpenBundleState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

### open_bundle.gui.impl.lobby.states.OpenBundleState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

### open_bundle.gui.impl.lobby.states.OpenBundleState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.OpenBundleState"
}

### open_bundle.gui.impl.lobby.states.OverviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

### open_bundle.gui.impl.lobby.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.impl.lobby.states.StylePreviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

### open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.SubScopeSubLayerState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehicleHubState__hangarSpace", 
    "_VehicleHubState__itemsCache", 
    "_VehicleHubState__onSpaceChanged", 
    "_VehicleHubState__setupTankTransformation", 
    "_VehicleHubState__soundExtension", 
    "_getEvents", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "cameraMover", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__setupTankTransformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.cameraMover

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.goTo

- Kind: method
- Signature: (cls, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.VehicleHubState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.states.VehicleHubState"
}

### open_bundle.gui.impl.lobby.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### open_bundle.gui.impl.lobby.states.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.states.isIntroShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.states.showIntro

- Kind: function
- Signature: (bundleID)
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

- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__calculateProbability (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillBonuses (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillCellCoordinates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillFixedReward (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillMainInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__fillPrice (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__getCellState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__getCurrentStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__getNextStepNumber (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__isEnoughMoney (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__lockSpoilerMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__makeNotificationLockKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__onItemShown (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__processNextStep (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__selectVehicle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__setInterruption (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__showPreview (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__unlockMessages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__unlockSpoilers (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._MainView__updateModel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._getCallbacks (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.MainView.getTooltipData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.MainView — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.states.MainView.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.states.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.OpenBundleState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.OpenBundleState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.OpenBundleState.getNavigationDescription (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.OpenBundleState.serializeParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.OpenBundleState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.OverviewState — INHERITS → gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.StylePreviewState — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__onSpaceChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._VehicleHubState__setupTankTransformation (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._getViewLoadCtx (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._onEntered (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState._onExited (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState.getSubhangarStateGroupConfig (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState.goTo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState.registerStates (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState.registerTransitions (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_METHOD → open_bundle.gui.impl.lobby.states.VehicleHubState.serializeParams (Runtime class dictionary)
- open_bundle.gui.impl.lobby.states.VehicleHubState — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.states.VehicleHubState.cameraMover (Runtime property descriptor)
- open_bundle.gui.impl.lobby.states.VehicleHubState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.VehicleHubState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- open_bundle.gui.impl.lobby.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:02Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 68 relationships.
