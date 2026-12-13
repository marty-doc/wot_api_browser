# dossiers2.common.utils runtime API

- Module: dossiers2.common.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:14Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### dossiers2.common.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "convertDossierToText", 
    "dossiers2", 
    "getDossierVersion", 
    "printAccountDossier", 
    "printClubDossier", 
    "printDossier", 
    "printDossierFromDescr", 
    "printRated7x7Dossier", 
    "printTankmanDossier", 
    "printVehicleDossier", 
    "print_function", 
    "struct"
  ]
}

### dossiers2.common.utils.convertDossierToText

- Kind: function
- Signature: (format, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.getDossierVersion

- Kind: function
- Signature: (dossierCompDescr, versionFormat, latestVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printAccountDossier

- Kind: function
- Signature: (accountDossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printClubDossier

- Kind: function
- Signature: (clubDossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printDossier

- Kind: function
- Signature: (dossier, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printDossierFromDescr

- Kind: function
- Signature: (dossierDescr, dossierGetter, format)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printRated7x7Dossier

- Kind: function
- Signature: (rated7x7DossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printTankmanDossier

- Kind: function
- Signature: (tankmanDossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.common.utils.printVehicleDossier

- Kind: function
- Signature: (vehicleDossierDescr)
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

- dossiers2.common.utils — IMPORTS → dossiers2 (Runtime module namespace reference)
- dossiers2.common.utils — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:14Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 2 relationships.
