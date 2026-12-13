# invoices_helpers runtime API

- Module: invoices_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### invoices_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_BINARY_SET_BLOCKS", 
    "ACCOUNT_DOSSIER_BLOCKS", 
    "ACCOUNT_DOSSIER_DICT_BLOCKS", 
    "ACCOUNT_DOSSIER_LIST_BLOCKS", 
    "ACCOUNT_DOSSIER_STATIC_BLOCKS", 
    "CLAN_DOSSIER_LIST_BLOCKS", 
    "DOSSIER_TYPE", 
    "absolute_import", 
    "checkAccountDossierOperation", 
    "checkClanDossierOperation", 
    "getLogDefaultsDossierOperation"
  ]
}

### invoices_helpers.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### invoices_helpers.checkAccountDossierOperation

- Kind: function
- Signature: (dossierType, blockName, recordName, opType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### invoices_helpers.checkClanDossierOperation

- Kind: function
- Signature: (dossierType, blockName, recordName, opType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### invoices_helpers.getLogDefaultsDossierOperation

- Kind: function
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 0 relationships.
