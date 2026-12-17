# AdventCalendarHOPersonality runtime API

- Module: AdventCalendarHOPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:17Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### AdventCalendarHOPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CalendarWindow", 
    "PurchaseDialogView", 
    "RewardWindow", 
    "absolute_import", 
    "fini", 
    "init", 
    "isHolidayOpsActive", 
    "preInit", 
    "registerAdventCalendarHOQuestRewardFormatter", 
    "registerAdventNotifications", 
    "registerCalendarWindow", 
    "registerPurchaseDialogView", 
    "registerRewardWindow", 
    "start"
  ]
}

### AdventCalendarHOPersonality.CalendarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### AdventCalendarHOPersonality.PurchaseDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_PurchaseDialogView__hoController", 
    "_PurchaseDialogView__onOpenBoxes", 
    "_PurchaseDialogView__onSwitchResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getChildComponents", 
    "_getEvents", 
    "_updatePrice", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

### AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onOpenBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onSwitchResource

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.PurchaseDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.RewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### AdventCalendarHOPersonality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/AdventCalendarHOPersonality.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/AdventCalendarHOPersonality.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.isHolidayOpsActive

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AdventCalendarHOPersonality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/AdventCalendarHOPersonality.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.registerAdventCalendarHOQuestRewardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.registerAdventNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.registerCalendarWindow

- Kind: function
- Signature: (validator, windowCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validator", 
      "windowCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.registerPurchaseDialogView

- Kind: function
- Signature: (validator, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validator", 
      "viewCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.registerRewardWindow

- Kind: function
- Signature: (validator, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validator", 
      "viewType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarHOPersonality.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/AdventCalendarHOPersonality.py", 
    "first_line": 26, 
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

- AdventCalendarHOPersonality.CalendarWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onOpenBoxes (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onSwitchResource (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._fillModel (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._getChildComponents (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._getEvents (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView._updatePrice (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_METHOD → AdventCalendarHOPersonality.PurchaseDialogView.createToolTipContent (Runtime class dictionary)
- AdventCalendarHOPersonality.PurchaseDialogView — DECLARES_PROPERTY → AdventCalendarHOPersonality.PurchaseDialogView.viewModel (Runtime property descriptor)
- AdventCalendarHOPersonality.PurchaseDialogView — INHERITS → advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- AdventCalendarHOPersonality.RewardWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:17Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 11 relationships.
