# gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view runtime API

- Module: gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:53Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BaseCrewDialogTemplateView", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_isClosed"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/base_crew_dialog_template_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.CREW_SOUND_OVERLAY_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView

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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._buttonClickHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._closeClickHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.addButton

- Kind: method
- Signature: (self, buttonPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.clearDisplayFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.dialogUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getButton

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getSubView

- Kind: method
- Signature: (self, placeHolderName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.removeBackgroundDimmer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundDimmerAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundImagePath

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setDisplayFlags

- Kind: method
- Signature: (self, *flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setSubView

- Kind: method
- Signature: (self, placeHolderName, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView", 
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

### gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._buttonClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._closeClickHandler (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.addButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.clearDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getButton (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.getSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.removeBackgroundDimmer (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setBackgroundImagePath (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setDisplayFlags (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setFocusedIndex (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_METHOD → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.setSubView (Runtime class dictionary)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.dialogUniqueID (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — DECLARES_PROPERTY → gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.DialogTemplateView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:53Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
