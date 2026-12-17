# gui.impl.lobby.marathon.marathon_reward_helper runtime API

- Module: gui.impl.lobby.marathon.marathon_reward_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:12Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.impl.lobby.marathon.marathon_reward_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IGuiLoader", 
    "IItemsCache", 
    "R", 
    "SpecialRewardData", 
    "Vehicle", 
    "dependency", 
    "formatEliteVehicle", 
    "getRewardImage", 
    "getRewardLabel", 
    "getRewardOverlayType", 
    "getVehicleStrID", 
    "int2roman", 
    "loadedViewPredicate", 
    "namedtuple", 
    "re", 
    "showMarathonReward"
  ]
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache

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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache", 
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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache", 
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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache", 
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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache", 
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

### gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SpecialRewardData(sourceName, congratsSourceId, vehicleName, vehicleLvl, vehicleIsElite, vehicleType, goToVehicleBtn, videoShownKey)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "congratsSourceId", 
    "goToVehicleBtn", 
    "sourceName", 
    "vehicleIsElite", 
    "vehicleLvl", 
    "vehicleName", 
    "vehicleType", 
    "videoShownKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SpecialRewardData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SpecialRewardData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.congratsSourceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.goToVehicleBtn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.sourceName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleIsElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.videoShownKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData"
}

### gui.impl.lobby.marathon.marathon_reward_helper.formatEliteVehicle

- Kind: function
- Signature: (isElite, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isElite", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardImage

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardLabel

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.getRewardOverlayType

- Kind: function
- Signature: (overlayType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "overlayType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.getVehicleStrID

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.loadedViewPredicate

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.marathon.marathon_reward_helper.showMarathonReward

- Kind: function
- Signature: (vehicleCD, videoShownKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleCD", 
      "videoShownKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/marathon/marathon_reward_helper.py", 
    "first_line": 29, 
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

- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._asdict (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._make (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_METHOD → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData._replace (Runtime class dictionary)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.congratsSourceId (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.goToVehicleBtn (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.sourceName (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleIsElite (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleLvl (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleName (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.vehicleType (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — DECLARES_PROPERTY → gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData.videoShownKey (Runtime property descriptor)
- gui.impl.lobby.marathon.marathon_reward_helper.SpecialRewardData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.marathon.marathon_reward_helper — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.impl.lobby.marathon.marathon_reward_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.marathon.marathon_reward_helper — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:12Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 35 relationships.
