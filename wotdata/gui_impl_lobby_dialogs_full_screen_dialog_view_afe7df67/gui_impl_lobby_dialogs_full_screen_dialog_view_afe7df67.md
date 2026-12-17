# gui.impl.lobby.dialogs.full_screen_dialog_view runtime API

- Module: gui.impl.lobby.dialogs.full_screen_dialog_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:31Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.full_screen_dialog_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BackportTooltipWindow", 
    "BrokenPromiseError", 
    "CachedBlur", 
    "Currency", 
    "CurrencyType", 
    "DialogButtons", 
    "DialogFlags", 
    "DialogResult", 
    "FormatResourceStringArgModel", 
    "FullScreenDialogBaseView", 
    "FullScreenDialogView", 
    "FullScreenDialogWindowModel", 
    "FullScreenDialogWindowWrapper", 
    "IGuiLoader", 
    "IItemsCache", 
    "LobbyWindow", 
    "NO_WGM_TOOLTIP_DATA", 
    "R", 
    "TViewModel", 
    "ViewImpl", 
    "WindowLayer", 
    "_logger", 
    "backport", 
    "createSimpleTooltip", 
    "createTooltipData", 
    "dependency", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "getCurrencyTooltipAlias", 
    "logging", 
    "patched_typing", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "ELITEXP", 
    "EQUIPCOIN", 
    "FREEXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DialogResult(result, data)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DialogResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DialogResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult.result

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getValue", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/format_resource_string_arg_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/format_resource_string_arg_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/format_resource_string_arg_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/format_resource_string_arg_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/format_resource_string_arg_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_FullScreenDialogView__createCurrencyTooltip", 
    "_FullScreenDialogView__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_itemsCache", 
    "_onAccept", 
    "_onAcceptClicked", 
    "_onCancel", 
    "_onCancelClicked", 
    "_onExitClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_removeListeners", 
    "_setBaseParams", 
    "_setTitleArgs", 
    "_stats", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip

- Kind: method
- Signature: (self, event, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._FullScreenDialogView__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onAcceptClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onCancelClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onExitClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._setBaseParams

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._setTitleArgs

- Kind: method
- Signature: (self, arrModel, frmtArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arrModel", 
      "frmtArgs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getAcceptButtonText", 
    "getCancelButtonText", 
    "getCredits", 
    "getCrystals", 
    "getDialogType", 
    "getFreexp", 
    "getGolds", 
    "getIsAcceptDisabled", 
    "getIsWalletAvailable", 
    "getTitleArgs", 
    "getTitleBody", 
    "onAcceptClicked", 
    "onCancelClicked", 
    "onExit", 
    "setAcceptButtonText", 
    "setCancelButtonText", 
    "setCredits", 
    "setCrystals", 
    "setDialogType", 
    "setFreexp", 
    "setGolds", 
    "setIsAcceptDisabled", 
    "setIsWalletAvailable", 
    "setTitleArgs", 
    "setTitleBody"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getAcceptButtonText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCancelButtonText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCrystals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getDialogType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getFreexp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getGolds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getIsAcceptDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getTitleArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getTitleBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setAcceptButtonText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCancelButtonText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCredits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCrystals

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setDialogType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setFreexp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setGolds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setIsAcceptDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setTitleArgs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setTitleBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/windows/full_screen_dialog_window_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "layoutID", 
      "wrappedViewClass", 
      "parent"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader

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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache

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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl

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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl", 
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

### gui.impl.lobby.dialogs.full_screen_dialog_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.full_screen_dialog_view._logger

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

### gui.impl.lobby.dialogs.full_screen_dialog_view.createSimpleTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "parent", 
      "event", 
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.getCurrencyTooltipAlias

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_dialog_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.set (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope.destroy (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope.registerObject (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.Currency — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._asdict (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._make (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult._replace (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult.data (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult.result (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.DialogResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.setName (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FormatResourceStringArgModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._FullScreenDialogView__createCurrencyTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._FullScreenDialogView__setStats (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onAccept (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onCancel (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onCancelClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onExitClicked (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._setBaseParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView._setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getAcceptButtonText (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCancelButtonText (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCredits (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getCrystals (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getDialogType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getFreexp (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getGolds (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getIsAcceptDisabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getTitleArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.getTitleBody (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setAcceptButtonText (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCancelButtonText (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCredits (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setCrystals (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setDialogType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setFreexp (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setGolds (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setIsAcceptDisabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel.setTitleBody (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_dialog_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow.getInstances (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_dialog_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.full_screen_dialog_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.dialogs.full_screen_dialog_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.full_screen_dialog_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.full_screen_dialog_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.full_screen_dialog_view — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.full_screen_dialog_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:31Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 147 relationships.
