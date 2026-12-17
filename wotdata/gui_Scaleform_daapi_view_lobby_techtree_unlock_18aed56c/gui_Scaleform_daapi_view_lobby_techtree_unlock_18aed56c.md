# gui.Scaleform.daapi.view.lobby.techtree.unlock runtime API

- Module: gui.Scaleform.daapi.view.lobby.techtree.unlock
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:43Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.techtree.unlock

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "Processor", 
    "RequestState", 
    "UnlockItemConfirmator", 
    "UnlockItemCtx", 
    "UnlockItemProcessor", 
    "UnlockItemValidator", 
    "UnlockStats", 
    "absolute_import", 
    "backport", 
    "dialogs", 
    "event_dispatcher", 
    "g_clientUpdateManager", 
    "g_techTreeDP", 
    "makeCostCtx", 
    "namedtuple", 
    "proc_plugs", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RequestState__states", 
    "inProcess", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.inProcess

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.received

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.sent

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UnlockItemConfirmator__destroy", 
    "_UnlockItemConfirmator__onBlueprintsModeChanged", 
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__onBlueprintsModeChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnlockItemCtx(itemCD, itemTypeID, parentCD, unlockIdx)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemCD", 
    "itemTypeID", 
    "parentCD", 
    "unlockIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnlockItemCtx object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnlockItemCtx object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx", 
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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.parentCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.unlockIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehTotalXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.techtree.unlock.makeCostCtx

- Kind: function
- Signature: (vehXP, xpCost, xpDiscount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehXP", 
      "xpCost", 
      "xpDiscount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.unlock.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__validate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._getResCodeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._response (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.getPluginsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.inProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.sent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__onBlueprintsModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._makeMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.parentCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.unlockIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._response (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator._validate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → gui.Scaleform.daapi.view.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:43Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
