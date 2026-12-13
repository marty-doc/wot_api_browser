# gui.impl.lobby.vehicle_compare.modifications_panel runtime API

- Module: gui.impl.lobby.vehicle_compare.modifications_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:07Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.modifications_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActionType", 
    "BaseProgressionLevelTooltipView", 
    "CmpPanelPairModificationTooltipView", 
    "CompareModificationModel", 
    "CompareModificationsPanelView", 
    "CompareModificationsPanelViewModel", 
    "CompareStepModel", 
    "PostProgressionActionTooltip", 
    "PostProgressionCompletion", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_ACTION_TOOLTIP_MAP", 
    "cmp_helpers", 
    "shared_events", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MODIFICATION", 
    "MODIFICATIONWITHFEATURE", 
    "PAIRMODIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BaseProgressionLevelTooltipView__fillModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsUnlocked", 
    "_getModificationType", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers

- Kind: method
- Signature: (self, vehicle, modifiers, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getIsUnlocked

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getModificationType

- Kind: method
- Signature: (self, postProgression, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "UNDEFINED", 
    "_initialize", 
    "getParentStepId", 
    "setParentStepId"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.getParentStepId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.setParentStepId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CompareModificationsPanelView__addListeners", 
    "_CompareModificationsPanelView__fillModificationModel", 
    "_CompareModificationsPanelView__onClearModifications", 
    "_CompareModificationsPanelView__onClose", 
    "_CompareModificationsPanelView__onConfigureModifications", 
    "_CompareModificationsPanelView__parseTooltipEvent", 
    "_CompareModificationsPanelView__removeListeners", 
    "_CompareModificationsPanelView__updateSteps", 
    "_CompareModificationsPanelView__vehItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "createToolTipContent", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__fillModificationModel

- Kind: method
- Signature: (self, modificationModel, step, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClearModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onConfigureModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__parseTooltipEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__updateSteps

- Kind: method
- Signature: (self, stepsArray, suitableSteps, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsEmpty", 
    "getSteps", 
    "getStepsType", 
    "onClearModifications", 
    "onClose", 
    "onConfigureModifications", 
    "setIsEmpty", 
    "setSteps"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getIsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getStepsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setIsEmpty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setSteps

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsInstalled", 
    "getLevel", 
    "getModificationType", 
    "modification", 
    "setIsInstalled", 
    "setLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getIsInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getModificationType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.modification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setIsInstalled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FEATURE", 
    "MULTIMOD", 
    "ROLESLOT", 
    "SIMPLEMOD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_compare.modifications_panel.ActionType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._BaseProgressionLevelTooltipView__fillModifiers (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getIsUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.BaseProgressionLevelTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CmpPanelPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.CmpPairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.getParentStepId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel.setParentStepId (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_modification_model.BaseModificationModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getIsEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.getStepsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setIsEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel.setSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__addListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__fillModificationModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClearModifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onClose (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__onConfigureModifications (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._CompareModificationsPanelView__updateSteps (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareModificationsPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.getModificationType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setIsInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel.modification (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.CompareStepModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionActionTooltip — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.modifications_panel.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.modifications_panel — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.modifications_panel — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.modifications_panel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:07Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 74 relationships.
