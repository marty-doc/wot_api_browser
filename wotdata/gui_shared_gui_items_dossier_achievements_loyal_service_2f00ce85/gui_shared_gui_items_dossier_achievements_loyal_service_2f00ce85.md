# gui.shared.gui_items.dossier.achievements.loyal_service runtime API

- Module: gui.shared.gui_items.dossier.achievements.loyal_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:08Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.loyal_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DeprecatedAchievement", 
    "LoyalServiceAchievement", 
    "absolute_import", 
    "backport", 
    "i18n"
  ]
}

### gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getUserDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.loyal_service — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:08Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.
