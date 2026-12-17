# comp7.gui.impl.lobby.meta_view.pages runtime API

- Module: comp7.gui.impl.lobby.meta_view.pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:25Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PageSubModelPresenter", 
    "SubModelPresenter", 
    "absolute_import", 
    "leaderboard_page", 
    "progression_page", 
    "rank_rewards_page", 
    "shop_page", 
    "weekly_quests_page", 
    "yearly_rewards_page", 
    "yearly_statistics_page"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pageId"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter"
}

### comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.getParentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.getViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.isLoaded (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter.parentView (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.pages.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.leaderboard_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.progression_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.rank_rewards_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.shop_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.weekly_quests_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.yearly_rewards_page (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.pages — IMPORTS → comp7.gui.impl.lobby.meta_view.pages.yearly_statistics_page (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:25Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 23 relationships.
