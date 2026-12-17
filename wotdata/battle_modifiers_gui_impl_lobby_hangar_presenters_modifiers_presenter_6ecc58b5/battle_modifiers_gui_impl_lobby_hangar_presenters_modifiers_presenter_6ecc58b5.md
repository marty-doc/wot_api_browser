# battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter runtime API

- Module: battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:32Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ModifiersHangarViewModel", 
    "ModifiersPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "fillStringsArray", 
    "typing"
  ]
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getModifiersDomains", 
    "getModifiersDomainsType", 
    "setModifiersDomains"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/hangar/modifiers_hangar_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/hangar/modifiers_hangar_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomainsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/hangar/modifiers_hangar_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.setModifiersDomains

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/hangar/modifiers_hangar_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ModifiersPresenter__invalidateModifiersDomains", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_updateData", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains

- Kind: method
- Signature: (self, modifiersDomains)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiersDomains"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/hangar/presenters/modifiers_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/hangar/presenters/modifiers_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/hangar/presenters/modifiers_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/hangar/presenters/modifiers_presenter.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent"
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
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

- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel._initialize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomains (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.getModifiersDomainsType (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel.setModifiersDomains (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersHangarViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._onLoading (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter._updateData (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_METHOD → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_PROPERTY → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — DECLARES_PROPERTY → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:32Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 33 relationships.
