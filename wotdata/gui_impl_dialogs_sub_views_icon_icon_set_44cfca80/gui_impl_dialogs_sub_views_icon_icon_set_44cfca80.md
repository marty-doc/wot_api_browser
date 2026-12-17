# gui.impl.dialogs.sub_views.icon.icon_set runtime API

- Module: gui.impl.dialogs.sub_views.icon.icon_set
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:21Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.icon.icon_set

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IItemsCache", 
    "IconPositionLogicEnum", 
    "IconSet", 
    "IconSetData", 
    "MultipleIconsSet", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache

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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSet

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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData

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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IconSetData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IconSetData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData", 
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

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.iconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.imageSubstitutions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.IconSetData"
}

### gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet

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

### gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet._onLoading

- Kind: method
- Signature: (self, iconResIDList, backgroundResIDList, overlayResIDList, iconPositionLogic, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet", 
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

### gui.impl.dialogs.sub_views.icon.icon_set._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconPositionLogicEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._asdict (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._make (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData._replace (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.iconRes (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.imageSubstitutions (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.icon.icon_set.IconSetData.label (Runtime property descriptor)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSetData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.IconSet — INHERITS → gui.impl.dialogs.sub_views.icon.multiple_icons_set.MultipleIconsSet (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet — DECLARES_METHOD → gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.icon.icon_set.MultipleIconsSet — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.icon.icon_set — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.icon.icon_set — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.icon_set — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.icon.icon_set — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:21Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 23 relationships.
