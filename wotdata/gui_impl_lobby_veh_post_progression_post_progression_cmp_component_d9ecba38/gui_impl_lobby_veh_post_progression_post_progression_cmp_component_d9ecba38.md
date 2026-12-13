# gui.impl.lobby.veh_post_progression.post_progression_cmp_component runtime API

- Module: gui.impl.lobby.veh_post_progression.post_progression_cmp_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:05Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CmpPairModificationTooltipView", 
    "CmpProgressionLevelTooltipView", 
    "Event", 
    "PostProgressionAvailability", 
    "PostProgressionBaseComponentView", 
    "PostProgressionCmpComponentView", 
    "PostProgressionCmpViewModel", 
    "PostProgressionCompletion", 
    "PostProgressionStepState", 
    "ProgressionState", 
    "R", 
    "StepState", 
    "_MULTI_STEP_STATE_MAP", 
    "_SINGLE_STEP_STATE_MAP", 
    "absolute_import", 
    "cmp_helpers", 
    "typing"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getState", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._getState

- Kind: method
- Signature: (self, step, modificationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._onLoading

- Kind: method
- Signature: (self, vehicle, stepID, modificationId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView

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
    "_getModificationType"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView._getModificationType

- Kind: method
- Signature: (self, postProgression, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_PostProgressionBaseComponentView__fillChildrenArray", 
    "_PostProgressionBaseComponentView__fillGridModel", 
    "_PostProgressionBaseComponentView__fillModificationsArray", 
    "_PostProgressionBaseComponentView__fillRestrictionsModel", 
    "_PostProgressionBaseComponentView__onMainStepSelectClick", 
    "_PostProgressionBaseComponentView__onMultiStepSelectClick", 
    "_PostProgressionBaseComponentView__onViewRendered", 
    "_PostProgressionBaseComponentView__updateSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_eventManager", 
    "_fillBonusesArray", 
    "_fillControlsModel", 
    "_fillModification", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_finalize", 
    "_initialize", 
    "_notifyCustomState", 
    "_onLoading", 
    "_onMainStepActionClick", 
    "_onMultiStepActionClick", 
    "_parseTooltipEvent", 
    "_removeListeners", 
    "_selectionProvider", 
    "_updateAll", 
    "_updateVehicle", 
    "_updateViewModel", 
    "_vehicle", 
    "onCustomProgressionState", 
    "onViewRendered", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray

- Kind: method
- Signature: (self, childrenArray, childrenIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel

- Kind: method
- Signature: (self, grid, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray

- Kind: method
- Signature: (self, modsArray, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel

- Kind: method
- Signature: (self, restrictionsModel, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillBonusesArray

- Kind: method
- Signature: (self, bonusesArray, kpiList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillControlsModel

- Kind: method
- Signature: (self, model, postProgression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillModification

- Kind: method
- Signature: (self, modModel, modification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillMultiStepModel

- Kind: method
- Signature: (self, stepModel, step, selectedModID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillPersistentBonuses

- Kind: method
- Signature: (self, bonuses, postProgression, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillSingleStepModel

- Kind: method
- Signature: (self, stepModel, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._notifyCustomState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMainStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMultiStepActionClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._parseTooltipEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateAll

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateVehicle

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateViewModel

- Kind: method
- Signature: (self, viewModel, availabilityReason, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PostProgressionCmpComponentView__onApplyAction", 
    "_PostProgressionCmpComponentView__onExitAction", 
    "_PostProgressionCmpComponentView__onResetAction", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_fillControlsModel", 
    "_fillMultiStepModel", 
    "_fillPersistentBonuses", 
    "_fillSingleStepModel", 
    "_removeListeners", 
    "_updateVehicle", 
    "_updateViewModel", 
    "createToolTipContent", 
    "invalidateVehicle", 
    "onExitAction", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onApplyAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onExitAction

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onResetAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillControlsModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillMultiStepModel

- Kind: method
- Signature: (self, stepModel, step, selectedModID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillPersistentBonuses

- Kind: method
- Signature: (self, bonuses, postProgression, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillSingleStepModel

- Kind: method
- Signature: (self, stepModel, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateViewModel

- Kind: method
- Signature: (self, viewModel, availabilityReason, completion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.invalidateVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "compareControl", 
    "getCompareControlType", 
    "onExitAction"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.compareControl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.getCompareControlType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel"
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion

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

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FINAL", 
    "INITIAL", 
    "TRANSITIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._getState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpPairModificationTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.pair_modification_tooltip_view.BasePairModificationTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView._getModificationType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.CmpProgressionLevelTooltipView — INHERITS → gui.impl.lobby.veh_post_progression.tooltips.level_tooltip_view.BaseProgressionLevelTooltipView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event.clear (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionAvailability — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillChildrenArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillGridModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillModificationsArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__fillRestrictionsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMainStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onMultiStepSelectClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._PostProgressionBaseComponentView__updateSelection (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillModification (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._finalize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._notifyCustomState (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onLoading (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMainStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._onMultiStepActionClick (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._parseTooltipEvent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateAll (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionBaseComponentView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onApplyAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onExitAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._PostProgressionCmpComponentView__onResetAction (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._addListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillControlsModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillMultiStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillPersistentBonuses (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._fillSingleStepModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.invalidateVehicle (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView.viewModel (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpComponentView — INHERITS → gui.impl.lobby.veh_post_progression.post_progression_base_component.PostProgressionBaseComponentView (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel — DECLARES_METHOD → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.getCompareControlType (Runtime class dictionary)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel — DECLARES_PROPERTY → gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel.compareControl (Runtime property descriptor)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCmpViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.post_progression_base_view_model.PostProgressionBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.PostProgressionStepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.ProgressionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component.StepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.veh_post_progression.post_progression_cmp_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:05Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 61 relationships.
