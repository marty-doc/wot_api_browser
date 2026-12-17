# gui.impl.dialogs.sub_views.icon.item_icon runtime API

- Module: gui.impl.dialogs.sub_views.icon.item_icon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:22Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.icon.item_icon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_FORMATTERS", 
    "IconSetData", 
    "ImageSubstitution", 
    "ItemIcons", 
    "MultipleIconsSet", 
    "R", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getIconResourceName", 
    "getNationLessName", 
    "int2roman", 
    "logging", 
    "optionalDeviceToIconSetDataFormatter", 
    "replaceHyphenToUnderscore", 
    "vehicleToIconSetDataFormatter"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache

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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IconSetData(iconRes, label, imageSubstitutions)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconRes", 
    "imageSubstitutions", 
    "label"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IconSetData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IconSetData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.iconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.imageSubstitutions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution", 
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

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution"
}

### gui.impl.dialogs.sub_views.icon.item_icon.ItemIcons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet._onLoading

- Kind: method
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "iconResIDList", 
      "backgroundResIDList", 
      "overlayResIDList", 
      "iconPositionLogic"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/multiple_icons_set.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.dialogs.sub_views.icon.item_icon.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.dialogs.sub_views.icon.item_icon._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.dialogs.sub_views.icon.item_icon.getIconResourceName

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.item_icon.getNationLessName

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.item_icon.int2roman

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

### gui.impl.dialogs.sub_views.icon.item_icon.optionalDeviceToIconSetDataFormatter

- Kind: function
- Signature: (optDevice, backgrounds, overlays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "optDevice", 
      "backgrounds", 
      "overlays"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/item_icon.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.item_icon.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.sub_views.icon.item_icon.vehicleToIconSetDataFormatter

- Kind: function
- Signature: (vehicle, backgrounds, overlays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "backgrounds", 
      "overlays"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/icon/item_icon.py", 
    "first_line": 24, 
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

- gui.impl.dialogs.sub_views.icon.item_icon.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.IconSetData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.item_icon.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.ItemIcons — INHERITS → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.item_icon.MultipleIconsSet — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.item_icon — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.icon.item_icon — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.item_icon — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:22Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 32 relationships.
