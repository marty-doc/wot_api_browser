# gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view runtime API

- Module: gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:02Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CancelButton", 
    "ConfirmButton", 
    "DialogTemplateView", 
    "MapOption", 
    "MapsBlacklistDialog", 
    "Placeholder", 
    "R", 
    "SelectOptionContent", 
    "SimpleTextTitle", 
    "_logger", 
    "backport", 
    "logging", 
    "time_formatters", 
    "typing"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_DialogTemplateView__appLoader", 
    "_DialogTemplateView__buttonPresenters", 
    "_DialogTemplateView__focusingSystem", 
    "_DialogTemplateView__uniqueID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buttonClickHandler", 
    "_closeClickHandler", 
    "_finalize", 
    "_onLoaded", 
    "_onLoading", 
    "_subViews", 
    "addButton", 
    "clearDisplayFlags", 
    "createToolTipContent", 
    "dialogUniqueID", 
    "getButton", 
    "getSubView", 
    "removeBackgroundDimmer", 
    "setBackgroundDimmerAlpha", 
    "setBackgroundImagePath", 
    "setDisplayFlags", 
    "setFocusedIndex", 
    "setSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placeHolderName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alpha"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "placeHolderName", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_updateIcon", 
    "_updateText", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption._updateIcon

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption._updateText

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillOptions", 
    "_getAdditionalData", 
    "_getEvents", 
    "_onLoading", 
    "_onSelectionChanged", 
    "_setContentMessage", 
    "_setTitle"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._fillOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._onSelectionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._setContentMessage

- Kind: method
- Signature: (self, mapAmount, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapAmount", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._setTitle

- Kind: method
- Signature: (self, mapAmount, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapAmount", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/default_dialog_place_holders.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SelectOptionContent__itemClickHandler", 
    "_SelectOptionContent__presenterList", 
    "_SelectOptionContent__selectedIndex", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "addOption", 
    "createToolTipContent", 
    "onSelectionChanged", 
    "selectedIndex", 
    "setMessage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._SelectOptionContent__itemClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.addOption

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.selectedIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.setMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/sub_views/content/select_option_content.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SimpleTextTitle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view._logger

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

- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption._updateIcon (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption._updateText (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapOption — INHERITS → gui.impl.dialogs.sub_views.content.select_option_content.SelectOptionBasePresenter (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._fillOptions (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._setContentMessage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog._setTitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.MapsBlacklistDialog — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.Placeholder — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._SelectOptionContent__itemClickHandler (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.addOption (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.setMessage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.selectedIndex (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SelectOptionContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view.SimpleTextTitle — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:02Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 50 relationships.
