# gui.veh_post_progression.vo_builders.base_page_vos runtime API

- Module: gui.veh_post_progression.vo_builders.base_page_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:59Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.vo_builders.base_page_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "R", 
    "backport", 
    "getBaseButtonsVO", 
    "getBaseDataVO", 
    "getBaseTitleVO", 
    "getIconResourceName", 
    "getNationLessName", 
    "getRoleTextWithIcon", 
    "text_styles", 
    "typing"
  ]
}

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseButtonsVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseDataVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseTitleVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.vo_builders.base_page_vos.getIconResourceName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.vo_builders.base_page_vos.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.veh_post_progression.vo_builders.base_page_vos.getRoleTextWithIcon

- Kind: function
- Signature: (role, roleLabel)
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

- gui.veh_post_progression.vo_builders.base_page_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.base_page_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.base_page_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:59Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
