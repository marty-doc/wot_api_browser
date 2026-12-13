# Static script analysis

- Source: scripts/client/gui/platform/wgnp/steam_account/request.pyc
- Source type: loose
- Package: 
- SHA-1: 294c270396730335a1e18ae127ebfafd1fb2f1c2
- Status: **BYTECODE_DECOMPILED**
- Module: request

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EmailStatusParams — class (line 6)
  - Bases: Params
- EmailStatusParams.url — assignment (line 7)
- EmailStatusParams.headers — assignment (line 8)
- EmailStatusParams.method — assignment (line 9)
- AddEmailParams — class (line 12)
  - Bases: Params
- AddEmailParams.response — assignment (line 13)
- AddEmailParams.url — assignment (line 14)
- AddEmailParams.headers — assignment (line 15)
- AddEmailParams.proofOfWorkURL — assignment (line 16)
- AddEmailParams.method — assignment (line 17)
- AddEmailParams.queryParams — assignment (line 18)
- AddEmailParams.postData — assignment (line 19)
- AddEmailParams.__init__ — method (line 21)
  - Arguments: self; urlHost; email
- ConfirmEmailParams — class (line 26)
  - Bases: Params
- ConfirmEmailParams.response — assignment (line 27)
- ConfirmEmailParams.url — assignment (line 28)
- ConfirmEmailParams.headers — assignment (line 29)
- ConfirmEmailParams.method — assignment (line 30)
- ConfirmEmailParams.__init__ — method (line 32)
  - Arguments: self; urlHost; code

## Imports and inheritance

- request -> constants (IMPORTS, line 2)
- request -> gui.platform.base.request (IMPORTS, line 3)
- request -> gui.platform.wgnp.steam_account.response (IMPORTS, line 4)
- request.EmailStatusParams -> Params (INHERITS, line 6)
- request.AddEmailParams -> Params (INHERITS, line 12)
- request.ConfirmEmailParams -> Params (INHERITS, line 26)

## Function and method calls

- AddEmailParams.__init__ -> super().__init__ (line 22)
- AddEmailParams.__init__ -> super (line 22)
- ConfirmEmailParams.__init__ -> super().__init__ (line 33)
- ConfirmEmailParams.__init__ -> super (line 33)

## Attribute access

- WG_GAMES.TANKS [LOAD] (line 19)
- super().__init__ [LOAD] (line 22)
- self.postData [LOAD] (line 23)
- super().__init__ [LOAD] (line 33)
- self.postData [LOAD] (line 34)

## Control flow and exception handling


## Name references

- WGNPSteamAccEmailAddResponse in AddEmailParams (line 13)
- WG_GAMES in AddEmailParams (line 19)
- super in AddEmailParams.__init__ (line 22)
- AddEmailParams in AddEmailParams.__init__ (line 22)
- self in AddEmailParams.__init__ (line 22)
- urlHost in AddEmailParams.__init__ (line 22)
- self in AddEmailParams.__init__ (line 23)
- email in AddEmailParams.__init__ (line 23)
- WGNPSteamAccEmailConfirmResponse in ConfirmEmailParams (line 27)
- super in ConfirmEmailParams.__init__ (line 33)
- ConfirmEmailParams in ConfirmEmailParams.__init__ (line 33)
- self in ConfirmEmailParams.__init__ (line 33)
- urlHost in ConfirmEmailParams.__init__ (line 33)
- self in ConfirmEmailParams.__init__ (line 34)
- code in ConfirmEmailParams.__init__ (line 34)
