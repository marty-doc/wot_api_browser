# fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view runtime API

- Module: fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:02Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunRandomDomainTooltipView", 
    "FunSubModeHolder", 
    "ModifiersDomainTooltipView", 
    "absolute_import", 
    "hasHoldingSubMode"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_domain_tooltip_view.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/tooltips/fun_random_domain_tooltip_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (subModesHolder, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesHolder"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "catchSubMode", 
    "getHoldingSubMode", 
    "releaseSubMode"
  ], 
  "bases": [
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.catchSubMode

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.getHoldingSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.releaseSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ModifiersDomainTooltipView__invalidateModifiers", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_invalidateSubModes", 
    "_modifiersDomain", 
    "_onLoading", 
    "getModifiersDataProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/impl/lobby/tooltips/modifiers_domain_tooltip_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView"
}

### fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.hasHoldingSubMode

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
    "first_line": 79, 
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

- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView — INHERITS → battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunRandomDomainTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.catchSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.getHoldingSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder.releaseSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.FunSubModeHolder — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._ModifiersDomainTooltipView__invalidateModifiers (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._invalidateSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.tooltips.fun_random_domain_tooltip_view.ModifiersDomainTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:02Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
