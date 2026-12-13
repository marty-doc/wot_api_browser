# AdventCalendarHOPersonality runtime API

- Module: AdventCalendarHOPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:05Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### AdventCalendarHOPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 4, 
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
  "attribute_count": 18, 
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
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView._PurchaseDialogView__onSwitchResource

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView._updatePrice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
}

### AdventCalendarHOPersonality.PurchaseDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarHOPersonality.PurchaseDialogView"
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
  "attribute_count": 4, 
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
  "callable": true
}

### AdventCalendarHOPersonality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.isHolidayOpsActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.registerAdventCalendarHOQuestRewardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.registerAdventNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.registerCalendarWindow

- Kind: function
- Signature: (validator, windowCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.registerPurchaseDialogView

- Kind: function
- Signature: (validator, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.registerRewardWindow

- Kind: function
- Signature: (validator, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AdventCalendarHOPersonality.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 11 relationships.
