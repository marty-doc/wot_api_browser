# grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view runtime API

- Module: grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:13Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AbilityTooltipView", 
    "AbilityTooltipViewModel", 
    "AbilityType", 
    "Gun", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "logging"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AbilityTooltipView__getAbilityData", 
    "_AbilityTooltipView__intCD", 
    "_AbilityTooltipView__itemsCache", 
    "_AbilityTooltipView__keyString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView._AbilityTooltipView__getAbilityData

- Kind: method
- Signature: (self, ability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/tooltips/ability_tooltip_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/tooltips/ability_tooltip_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAbilityType", 
    "getDebuffDuration", 
    "getDescription", 
    "getDuration", 
    "getKeyString", 
    "getName", 
    "getRadius", 
    "setAbilityType", 
    "setDebuffDuration", 
    "setDescription", 
    "setDuration", 
    "setKeyString", 
    "setName", 
    "setRadius"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getAbilityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDebuffDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getKeyString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setAbilityType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDebuffDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setKeyString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setRadius

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/tooltips/ability_tooltip_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ABILITY", 
    "GUN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "aimingTime", 
    "animateEmblemSlots", 
    "autoShoot", 
    "autoreload", 
    "autoreloadHasBoost", 
    "burst", 
    "clip", 
    "controllableReload", 
    "copy", 
    "customizableVehicleAreas", 
    "drivenJoints", 
    "dualAccuracy", 
    "dualGun", 
    "edgeByVisualModel", 
    "effects", 
    "effectsCaliber", 
    "forcedReloadTime", 
    "hasClip", 
    "impulse", 
    "invisibilityFactorAtShot", 
    "isDamageMutable", 
    "maxAmmo", 
    "mechanicsParams", 
    "multiGun", 
    "multiGunState", 
    "muzzleBrake", 
    "objectSlots", 
    "pitchLimits", 
    "prefabBased", 
    "prefabEffects", 
    "prefabs", 
    "recoil", 
    "reloadEffect", 
    "reloadTime", 
    "rotationSpeed", 
    "secondaryGunID", 
    "shootImpulses", 
    "shotDispersionAngle", 
    "shotDispersionFactors", 
    "shotOffset", 
    "shots", 
    "slotPrefabs", 
    "staticPitch", 
    "staticTurretYaw", 
    "turretYawLimits", 
    "twinGun"
  ], 
  "bases": [
    "items.vehicle_items.InstallableItem"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.copy

- Kind: method
- Signature: (source, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "source"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicle_items.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.hasClip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.multiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.prefabBased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings"
}

### grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getAbilityType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.getRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setAbilityType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel.setRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView._AbilityTooltipView__getAbilityData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.AbilityType — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.copy (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.hasClip (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.multiGun (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun.prefabBased (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.Gun — INHERITS → items.vehicle_items.InstallableItem (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.items (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_METHOD → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.model (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.tooltips.ability_tooltip_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:13Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 62 relationships.
