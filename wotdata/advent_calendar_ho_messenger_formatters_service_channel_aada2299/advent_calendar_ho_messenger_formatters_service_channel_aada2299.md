# advent_calendar_ho.messenger.formatters.service_channel runtime API

- Module: advent_calendar_ho.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:05Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### advent_calendar_ho.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AdventCalendarHOProgressionAchievesFormatter", 
    "AdventCalendarProgressionAchievesFormatter", 
    "HOInvoiceReceivedFormatter", 
    "TOY_COLLECTIONS", 
    "_getToys", 
    "absolute_import", 
    "defaultdict", 
    "g_settings", 
    "getCoinToken"
  ]
}

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
  ]
}

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter._processHOTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxAchievesFormatter"
  ]
}

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOInvoiceReceivedFormatter__packToys", 
    "_composeOperations", 
    "getToysString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys

- Kind: method
- Signature: (data, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### advent_calendar_ho.messenger.formatters.service_channel._getToys

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.messenger.formatters.service_channel.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### advent_calendar_ho.messenger.formatters.service_channel.getCoinToken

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

- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter._processHOTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter — INHERITS → advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter — INHERITS → messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — INHERITS → messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:26Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.
