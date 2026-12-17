# fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item runtime API

- Module: fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:59Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunProgressionWatcher", 
    "FunRandomProgressionStatus", 
    "FunRandomSelectorItem", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "LootBoxTokensBonus", 
    "ModeSelectorCardTypes", 
    "ModeSelectorFunRandomModel", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "ModeSelectorTooltipsConstants", 
    "R", 
    "SimpleFunProgressionStatus", 
    "_PROGRESSION_STATUS_MAP", 
    "absolute_import", 
    "avoidSubModesStates", 
    "backport", 
    "createSelectorHelper", 
    "defineProgressionStatus", 
    "g_clientUpdateManager", 
    "getFormattedTimeLeft", 
    "hasActiveProgression", 
    "hasAnySubMode", 
    "hasMultipleSubModes", 
    "math_utils", 
    "packPerformanceAlertInfo", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE_FINAL", 
    "ACTIVE_INFINITE_FINAL", 
    "ACTIVE_INFINITE_RESETTABLE", 
    "ACTIVE_RESETTABLE", 
    "COMPLETED_FINAL", 
    "COMPLETED_RESETTABLE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_FunRandomSelectorItem__addListeners", 
    "_FunRandomSelectorItem__fillCardModel", 
    "_FunRandomSelectorItem__fillProgression", 
    "_FunRandomSelectorItem__fillProgressionReward", 
    "_FunRandomSelectorItem__getStatusText", 
    "_FunRandomSelectorItem__getTimeLeftText", 
    "_FunRandomSelectorItem__invalidateAll", 
    "_FunRandomSelectorItem__invalidateNewLabel", 
    "_FunRandomSelectorItem__invalidateProgression", 
    "_FunRandomSelectorItem__invalidateProgressionTimer", 
    "_FunRandomSelectorItem__invalidateRewards", 
    "_FunRandomSelectorItem__invalidateSubModesTimer", 
    "_FunRandomSelectorItem__reloadModeHelper", 
    "_FunRandomSelectorItem__removeListeners", 
    "_FunRandomSelectorItem__subModesHelper", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getModeStringsRoot", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "checkHeaderNavigation", 
    "handleInfoPageClick", 
    "setDisabledProgression", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillCardModel

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgression

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgressionReward

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getStatusText

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getTimeLeftText

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateAll

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateNewLabel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgression

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgressionTimer

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateSubModesTimer

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__reloadModeHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._getModeStringsRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isNewLabelVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.checkHeaderNavigation

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.setDisabledProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_card_types.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.getWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.widget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/tooltips/mode_selector_tooltips_constants.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "RESETTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.avoidSubModesStates

- Kind: function
- Signature: (states=(), defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "states", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.createSelectorHelper

- Kind: function
- Signature: (subModes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_helpers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.defineProgressionStatus

- Kind: function
- Signature: (progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.getFormattedTimeLeft

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasAnySubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasMultipleSubModes

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.packPerformanceAlertInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "performanceModel", 
      "performanceGroup", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillCardModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgressionReward (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getStatusText (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getTimeLeftText (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateNewLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgressionTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateSubModesTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__reloadModeHelper (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._getModeStringsRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isInfoIconVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isNewLabelVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onDisposing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onInitializing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.checkHeaderNavigation (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.handleInfoPageClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesState — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.format (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.getWidgetType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.widget (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants — DECLARES_METHOD → fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item — IMPORTS → math_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:59Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 91 relationships.
