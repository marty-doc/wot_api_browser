# gui.badges.BadgesCollector runtime API

- Module: gui.badges.BadgesCollector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:06Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.badges.BadgesCollector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BadgesCollector", 
    "defaultdict", 
    "operator", 
    "typing"
  ]
}

### gui.badges.BadgesCollector.BadgesCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BadgesCollector__clear", 
    "_BadgesCollector__isNotReceivedPrefixBadges", 
    "_BadgesCollector__isNotReceivedSuffixBadge", 
    "_BadgesCollector__isReceivedPrefixBadges", 
    "_BadgesCollector__isSuffixAchivedBadge", 
    "_BadgesCollector__preprocessBadges", 
    "getNotReceivedPrefixBadges", 
    "getNotReceivedSuffixBadges", 
    "getReceivedPrefixBadges", 
    "getSuffixAchievedBadges", 
    "updateCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges

- Kind: method
- Signature: (self, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge

- Kind: method
- Signature: (self, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isReceivedPrefixBadges

- Kind: method
- Signature: (self, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isSuffixAchivedBadge

- Kind: method
- Signature: (self, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__preprocessBadges

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector.getNotReceivedPrefixBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector.getNotReceivedSuffixBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector.getReceivedPrefixBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector.getSuffixAchievedBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.BadgesCollector.updateCollector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.badges.BadgesCollector.BadgesCollector"
}

### gui.badges.BadgesCollector.defaultdict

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__clear (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isNotReceivedSuffixBadge (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__isSuffixAchivedBadge (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector._BadgesCollector__preprocessBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector.getNotReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector.getNotReceivedSuffixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector.getReceivedPrefixBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector.getSuffixAchievedBadges (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — DECLARES_METHOD → gui.badges.BadgesCollector.BadgesCollector.updateCollector (Runtime class dictionary)
- gui.badges.BadgesCollector.BadgesCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.badges.BadgesCollector.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.badges.BadgesCollector — IMPORTS → operator (Runtime module namespace reference)
- gui.badges.BadgesCollector — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:57Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
