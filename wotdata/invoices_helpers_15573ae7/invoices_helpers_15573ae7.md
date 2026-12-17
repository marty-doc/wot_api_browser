# invoices_helpers runtime API

- Module: invoices_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:40Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### invoices_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 7, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dossierType", 
      "blockName", 
      "recordName", 
      "opType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/invoices_helpers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### invoices_helpers.checkClanDossierOperation

- Kind: function
- Signature: (dossierType, blockName, recordName, opType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "dossierType", 
      "blockName", 
      "recordName", 
      "opType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/invoices_helpers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### invoices_helpers.getLogDefaultsDossierOperation

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "finOpType", 
      "itemTypeIdx", 
      "partnerID", 
      "actionSetID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/invoices_helpers.py", 
    "first_line": 65, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:40Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 0 relationships.
