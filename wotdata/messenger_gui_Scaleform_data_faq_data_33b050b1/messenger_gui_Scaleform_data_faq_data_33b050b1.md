# messenger.gui.Scaleform.data.faq_data runtime API

- Module: messenger.gui.Scaleform.data.faq_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:13Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.data.faq_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ANSWER_FORMAT", 
    "FAQItem", 
    "FAQList", 
    "IGuiLoader", 
    "OpenLinkEvent", 
    "QUESTION_FORMAT", 
    "R", 
    "SUPPORTED_LINKS_EVENTS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_settings", 
    "logging", 
    "namedtuple", 
    "range", 
    "viewitems"
  ]
}

### messenger.gui.Scaleform.data.faq_data.ANSWER_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FAQItem(number, question, answer)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "answer", 
    "number", 
    "question"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.gui.Scaleform.data.faq_data.FAQItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FAQItem object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FAQItem object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem.answer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem.number

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQItem.question

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQItem"
}

### messenger.gui.Scaleform.data.faq_data.FAQList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FAQList__buildLinks", 
    "_FAQList__buildList", 
    "_FAQList__findAnswerWithSuffix", 
    "_FAQList__formatLinksInAnswer", 
    "clear", 
    "getItem", 
    "getIterator", 
    "gui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__findAnswerWithSuffix

- Kind: method
- Signature: (self, answer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__formatLinksInAnswer

- Kind: method
- Signature: (self, answer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.FAQList.getIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.FAQList"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.IGuiLoader"
}

### messenger.gui.Scaleform.data.faq_data.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### messenger.gui.Scaleform.data.faq_data.QUESTION_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.gui.Scaleform.data.faq_data._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.gui.Scaleform.data.faq_data.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.Scaleform.data.faq_data.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### messenger.gui.Scaleform.data.faq_data.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.faq_data.range"
}

### messenger.gui.Scaleform.data.faq_data.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQItem._asdict (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQItem._make (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQItem._replace (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.FAQItem.answer (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.FAQItem.number (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.FAQItem.question (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.FAQItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildLinks (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__buildList (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__findAnswerWithSuffix (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList._FAQList__formatLinksInAnswer (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList.getItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.FAQList.getIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.FAQList — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.IGuiLoader.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.IGuiLoader.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.entitiesFactory (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.formatters (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.layoutManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.resourceManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.scale (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.systemLocale (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.tutorial (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.uiLogger (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.IGuiLoader.windowsManager (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.range.count (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_METHOD → messenger.gui.Scaleform.data.faq_data.range.index (Runtime class dictionary)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.range.start (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.range.step (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range — DECLARES_PROPERTY → messenger.gui.Scaleform.data.faq_data.range.stop (Runtime property descriptor)
- messenger.gui.Scaleform.data.faq_data.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- messenger.gui.Scaleform.data.faq_data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.gui.Scaleform.data.faq_data — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.faq_data — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:13Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 38 relationships.
