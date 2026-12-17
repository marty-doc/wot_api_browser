# _winreg runtime API

- Module: _winreg
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:56Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### _winreg

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module provides access to the Windows registry API.

Functions:

CloseKey() - Closes a registry key.
ConnectRegistry() - Establishes a connection to a predefined registry handle
                    on another computer.
CreateKey() - Creates the specified key, or opens it if it already exists.
DeleteKey() - Deletes the specified key.
DeleteValue() - Removes a named value from the specified registry key.
EnumKey() - Enumerates subkeys of the specified open registry key.
EnumValue() - Enumerates values of the specified open registry key.
ExpandEnvironmentStrings() - Expand the env strings in a REG_EXPAND_SZ string.
FlushKey() - Writes all the attributes of the specified key to the registry.
LoadKey() - Creates a subkey under HKEY_USER or HKEY_LOCAL_MACHINE and stores
            registration information from a specified file into that subkey.
OpenKey() - Alias for <om win32api.RegOpenKeyEx>
OpenKeyEx() - Opens the specified key.
QueryValue() - Retrieves the value associated with the unnamed value for a
               specified key in the registry.
QueryValueEx() - Retrieves the type and data for a specified value name
                 associated with an open registry key.
QueryInfoKey() - Returns information about the specified key.
SaveKey() - Saves the specified key, and all its subkeys a file.
SetValue() - Associates a value with a specified key.
SetValueEx() - Stores data in the value field of an open registry key.

Special objects:

HKEYType -- type object for HKEY objects
error -- exception raised for Win32 errors

Integer constants:
Many constants are defined - see the documentation for each function
to see what constants are used, and where.

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "CloseKey", 
    "ConnectRegistry", 
    "CreateKey", 
    "CreateKeyEx", 
    "DeleteKey", 
    "DeleteKeyEx", 
    "DeleteValue", 
    "DisableReflectionKey", 
    "EnableReflectionKey", 
    "EnumKey", 
    "EnumValue", 
    "ExpandEnvironmentStrings", 
    "FlushKey", 
    "HKEYType", 
    "HKEY_CLASSES_ROOT", 
    "HKEY_CURRENT_CONFIG", 
    "HKEY_CURRENT_USER", 
    "HKEY_DYN_DATA", 
    "HKEY_LOCAL_MACHINE", 
    "HKEY_PERFORMANCE_DATA", 
    "HKEY_USERS", 
    "KEY_ALL_ACCESS", 
    "KEY_CREATE_LINK", 
    "KEY_CREATE_SUB_KEY", 
    "KEY_ENUMERATE_SUB_KEYS", 
    "KEY_EXECUTE", 
    "KEY_NOTIFY", 
    "KEY_QUERY_VALUE", 
    "KEY_READ", 
    "KEY_SET_VALUE", 
    "KEY_WOW64_32KEY", 
    "KEY_WOW64_64KEY", 
    "KEY_WRITE", 
    "LoadKey", 
    "OpenKey", 
    "OpenKeyEx", 
    "QueryInfoKey", 
    "QueryReflectionKey", 
    "QueryValue", 
    "QueryValueEx", 
    "REG_BINARY", 
    "REG_CREATED_NEW_KEY", 
    "REG_DWORD", 
    "REG_DWORD_BIG_ENDIAN", 
    "REG_DWORD_LITTLE_ENDIAN", 
    "REG_EXPAND_SZ", 
    "REG_FULL_RESOURCE_DESCRIPTOR", 
    "REG_LEGAL_CHANGE_FILTER", 
    "REG_LEGAL_OPTION", 
    "REG_LINK", 
    "REG_MULTI_SZ", 
    "REG_NONE", 
    "REG_NOTIFY_CHANGE_ATTRIBUTES", 
    "REG_NOTIFY_CHANGE_LAST_SET", 
    "REG_NOTIFY_CHANGE_NAME", 
    "REG_NOTIFY_CHANGE_SECURITY", 
    "REG_NO_LAZY_FLUSH", 
    "REG_OPENED_EXISTING_KEY", 
    "REG_OPTION_BACKUP_RESTORE", 
    "REG_OPTION_CREATE_LINK", 
    "REG_OPTION_NON_VOLATILE", 
    "REG_OPTION_OPEN_LINK", 
    "REG_OPTION_RESERVED", 
    "REG_OPTION_VOLATILE", 
    "REG_REFRESH_HIVE", 
    "REG_RESOURCE_LIST", 
    "REG_RESOURCE_REQUIREMENTS_LIST", 
    "REG_SZ", 
    "REG_WHOLE_HIVE_VOLATILE", 
    "SaveKey", 
    "SetValue", 
    "SetValueEx", 
    "error"
  ]
}

### _winreg.CloseKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

CloseKey(hkey) - Closes a previously opened registry key.

The hkey argument specifies a previously opened key.

Note that if the key is not closed using this method, it will be
closed when the hkey object is destroyed by Python.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "CloseKey(hkey) - Closes a previously opened registry key.\n\nThe hkey argument specifies a previously opened key.\n\nNote that if the key is not closed using this method, it will be\nclosed when the hkey object is destroyed by Python.", 
    "kind": "native_callable"
  }
}

### _winreg.ConnectRegistry

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

key = ConnectRegistry(computer_name, key) - Establishes a connection to a predefined registry handle on another computer.

computer_name is the name of the remote computer, of the form \\computername.
 If None, the local computer is used.
key is the predefined handle to connect to.

The return value is the handle of the opened key.
If the function fails, a WindowsError exception is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "key = ConnectRegistry(computer_name, key) - Establishes a connection to a predefined registry handle on another computer.\n\ncomputer_name is the name of the remote computer, of the form \\\\computername.\n If None, the local computer is used.\nkey is the predefined handle to connect to.\n\nThe return value is the handle of the opened key.\nIf the function fails, a WindowsError exception is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.CreateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

key = CreateKey(key, sub_key) - Creates or opens the specified key.

key is an already open key, or one of the predefined HKEY_* constants
sub_key is a string that names the key this method opens or creates.
 If key is one of the predefined keys, sub_key may be None. In that case,
 the handle returned is the same key handle passed in to the function.

If the key already exists, this function opens the existing key

The return value is the handle of the opened key.
If the function fails, an exception is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "key = CreateKey(key, sub_key) - Creates or opens the specified key.\n\nkey is an already open key, or one of the predefined HKEY_* constants\nsub_key is a string that names the key this method opens or creates.\n If key is one of the predefined keys, sub_key may be None. In that case,\n the handle returned is the same key handle passed in to the function.\n\nIf the key already exists, this function opens the existing key\n\nThe return value is the handle of the opened key.\nIf the function fails, an exception is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.CreateKeyEx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

key = CreateKeyEx(key, sub_key, res, sam) - Creates or opens the specified key.

key is an already open key, or one of the predefined HKEY_* constants
sub_key is a string that names the key this method opens or creates.
res is a reserved integer, and must be zero.  Default is zero.
sam is an integer that specifies an access mask that describes the desired
 If key is one of the predefined keys, sub_key may be None. In that case,
 the handle returned is the same key handle passed in to the function.

If the key already exists, this function opens the existing key

The return value is the handle of the opened key.
If the function fails, an exception is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "key = CreateKeyEx(key, sub_key, res, sam) - Creates or opens the specified key.\n\nkey is an already open key, or one of the predefined HKEY_* constants\nsub_key is a string that names the key this method opens or creates.\nres is a reserved integer, and must be zero.  Default is zero.\nsam is an integer that specifies an access mask that describes the desired\n If key is one of the predefined keys, sub_key may be None. In that case,\n the handle returned is the same key handle passed in to the function.\n\nIf the key already exists, this function opens the existing key\n\nThe return value is the handle of the opened key.\nIf the function fails, an exception is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.DeleteKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

DeleteKey(key, sub_key) - Deletes the specified key.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that must be a subkey of the key identified by the key parameter.
 This value must not be None, and the key may not have subkeys.

This method can not delete keys with subkeys.

If the method succeeds, the entire key, including all of its values,
is removed.  If the method fails, a WindowsError exception is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "DeleteKey(key, sub_key) - Deletes the specified key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that must be a subkey of the key identified by the key parameter.\n This value must not be None, and the key may not have subkeys.\n\nThis method can not delete keys with subkeys.\n\nIf the method succeeds, the entire key, including all of its values,\nis removed.  If the method fails, a WindowsError exception is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.DeleteKeyEx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

DeleteKeyEx(key, sub_key, sam, res) - Deletes the specified key.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that must be a subkey of the key identified by the key parameter.
res is a reserved integer, and must be zero.  Default is zero.
sam is an integer that specifies an access mask that describes the desired
 This value must not be None, and the key may not have subkeys.

This method can not delete keys with subkeys.

If the method succeeds, the entire key, including all of its values,
is removed.  If the method fails, a WindowsError exception is raised.
On unsupported Windows versions, NotImplementedError is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "DeleteKeyEx(key, sub_key, sam, res) - Deletes the specified key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that must be a subkey of the key identified by the key parameter.\nres is a reserved integer, and must be zero.  Default is zero.\nsam is an integer that specifies an access mask that describes the desired\n This value must not be None, and the key may not have subkeys.\n\nThis method can not delete keys with subkeys.\n\nIf the method succeeds, the entire key, including all of its values,\nis removed.  If the method fails, a WindowsError exception is raised.\nOn unsupported Windows versions, NotImplementedError is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.DeleteValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

DeleteValue(key, value) - Removes a named value from a registry key.

key is an already open key, or any one of the predefined HKEY_* constants.
value is a string that identifies the value to remove.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "DeleteValue(key, value) - Removes a named value from a registry key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nvalue is a string that identifies the value to remove.", 
    "kind": "native_callable"
  }
}

### _winreg.DisableReflectionKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Disables registry reflection for 32-bit processes running on a 64-bit
Operating System.  Will generally raise NotImplementedError if executed on
a 32-bit Operating System.
If the key is not on the reflection list, the function succeeds but has no effect.
Disabling reflection for a key does not affect reflection of any subkeys.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Disables registry reflection for 32-bit processes running on a 64-bit\nOperating System.  Will generally raise NotImplementedError if executed on\na 32-bit Operating System.\nIf the key is not on the reflection list, the function succeeds but has no effect.\nDisabling reflection for a key does not affect reflection of any subkeys.", 
    "kind": "native_callable"
  }
}

### _winreg.EnableReflectionKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Restores registry reflection for the specified disabled key.
Will generally raise NotImplementedError if executed on a 32-bit Operating System.
Restoring reflection for a key does not affect reflection of any subkeys.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Restores registry reflection for the specified disabled key.\nWill generally raise NotImplementedError if executed on a 32-bit Operating System.\nRestoring reflection for a key does not affect reflection of any subkeys.", 
    "kind": "native_callable"
  }
}

### _winreg.EnumKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string = EnumKey(key, index) - Enumerates subkeys of an open registry key.

key is an already open key, or any one of the predefined HKEY_* constants.
index is an integer that identifies the index of the key to retrieve.

The function retrieves the name of one subkey each time it is called.
It is typically called repeatedly until a WindowsError exception is
raised, indicating no more values are available.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "string = EnumKey(key, index) - Enumerates subkeys of an open registry key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nindex is an integer that identifies the index of the key to retrieve.\n\nThe function retrieves the name of one subkey each time it is called.\nIt is typically called repeatedly until a WindowsError exception is\nraised, indicating no more values are available.", 
    "kind": "native_callable"
  }
}

### _winreg.EnumValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tuple = EnumValue(key, index) - Enumerates values of an open registry key.
key is an already open key, or any one of the predefined HKEY_* constants.
index is an integer that identifies the index of the value to retrieve.

The function retrieves the name of one subkey each time it is called.
It is typically called repeatedly, until a WindowsError exception
is raised, indicating no more values.

The result is a tuple of 3 items:
value_name is a string that identifies the value.
value_data is an object that holds the value data, and whose type depends
 on the underlying registry type.
data_type is an integer that identifies the type of the value data.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tuple = EnumValue(key, index) - Enumerates values of an open registry key.\nkey is an already open key, or any one of the predefined HKEY_* constants.\nindex is an integer that identifies the index of the value to retrieve.\n\nThe function retrieves the name of one subkey each time it is called.\nIt is typically called repeatedly, until a WindowsError exception\nis raised, indicating no more values.\n\nThe result is a tuple of 3 items:\nvalue_name is a string that identifies the value.\nvalue_data is an object that holds the value data, and whose type depends\n on the underlying registry type.\ndata_type is an integer that identifies the type of the value data.", 
    "kind": "native_callable"
  }
}

### _winreg.ExpandEnvironmentStrings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string = ExpandEnvironmentStrings(string) - Expand environment vars.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "string = ExpandEnvironmentStrings(string) - Expand environment vars.\n", 
    "kind": "native_callable"
  }
}

### _winreg.FlushKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

FlushKey(key) - Writes all the attributes of a key to the registry.

key is an already open key, or any one of the predefined HKEY_* constants.

It is not necessary to call RegFlushKey to change a key.
Registry changes are flushed to disk by the registry using its lazy flusher.
Registry changes are also flushed to disk at system shutdown.
Unlike CloseKey(), the FlushKey() method returns only when all the data has
been written to the registry.
An application should only call FlushKey() if it requires absolute certainty that registry changes are on disk.
If you don't know whether a FlushKey() call is required, it probably isn't.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "FlushKey(key) - Writes all the attributes of a key to the registry.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\n\nIt is not necessary to call RegFlushKey to change a key.\nRegistry changes are flushed to disk by the registry using its lazy flusher.\nRegistry changes are also flushed to disk at system shutdown.\nUnlike CloseKey(), the FlushKey() method returns only when all the data has\nbeen written to the registry.\nAn application should only call FlushKey() if it requires absolute certainty that registry changes are on disk.\nIf you don't know whether a FlushKey() call is required, it probably isn't.", 
    "kind": "native_callable"
  }
}

### _winreg.HKEYType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PyHKEY Object - A Python object, representing a win32 registry key.

This object wraps a Windows HKEY object, automatically closing it when
the object is destroyed.  To guarantee cleanup, you can call either
the Close() method on the PyHKEY, or the CloseKey() method.

All functions which accept a handle object also accept an integer - 
however, use of the handle object is encouraged.

Functions:
Close() - Closes the underlying handle.
Detach() - Returns the integer Win32 handle, detaching it from the object

Properties:
handle - The integer Win32 handle.

Operations:
__nonzero__ - Handles with an open object return true, otherwise false.
__int__ - Converting a handle to an integer returns the Win32 handle.
__cmp__ - Handle objects are compared using the handle value.

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Close", 
    "Detach", 
    "handle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _winreg.KEY_ALL_ACCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_CREATE_LINK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_CREATE_SUB_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_ENUMERATE_SUB_KEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_EXECUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_NOTIFY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_QUERY_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_READ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_SET_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_WOW64_32KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_WOW64_64KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.KEY_WRITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.LoadKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

LoadKey(key, sub_key, file_name) - Creates a subkey under the specified key
and stores registration information from a specified file into that subkey.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that identifies the sub_key to load
file_name is the name of the file to load registry data from.
 This file must have been created with the SaveKey() function.
 Under the file allocation table (FAT) file system, the filename may not
have an extension.

A call to LoadKey() fails if the calling process does not have the
SE_RESTORE_PRIVILEGE privilege.

If key is a handle returned by ConnectRegistry(), then the path specified
in fileName is relative to the remote computer.

The docs imply key must be in the HKEY_USER or HKEY_LOCAL_MACHINE tree

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "LoadKey(key, sub_key, file_name) - Creates a subkey under the specified key\nand stores registration information from a specified file into that subkey.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that identifies the sub_key to load\nfile_name is the name of the file to load registry data from.\n This file must have been created with the SaveKey() function.\n Under the file allocation table (FAT) file system, the filename may not\nhave an extension.\n\nA call to LoadKey() fails if the calling process does not have the\nSE_RESTORE_PRIVILEGE privilege.\n\nIf key is a handle returned by ConnectRegistry(), then the path specified\nin fileName is relative to the remote computer.\n\nThe docs imply key must be in the HKEY_USER or HKEY_LOCAL_MACHINE tree", 
    "kind": "native_callable"
  }
}

### _winreg.OpenKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

key = OpenKey(key, sub_key, res = 0, sam = KEY_READ) - Opens the specified key.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that identifies the sub_key to open
res is a reserved integer, and must be zero.  Default is zero.
sam is an integer that specifies an access mask that describes the desired
 security access for the key.  Default is KEY_READ

The result is a new handle to the specified key
If the function fails, a WindowsError exception is raised.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "key = OpenKey(key, sub_key, res = 0, sam = KEY_READ) - Opens the specified key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that identifies the sub_key to open\nres is a reserved integer, and must be zero.  Default is zero.\nsam is an integer that specifies an access mask that describes the desired\n security access for the key.  Default is KEY_READ\n\nThe result is a new handle to the specified key\nIf the function fails, a WindowsError exception is raised.", 
    "kind": "native_callable"
  }
}

### _winreg.OpenKeyEx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

See OpenKey()

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "See OpenKey()", 
    "kind": "native_callable"
  }
}

### _winreg.QueryInfoKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tuple = QueryInfoKey(key) - Returns information about a key.

key is an already open key, or any one of the predefined HKEY_* constants.

The result is a tuple of 3 items:An integer that identifies the number of sub keys this key has.
An integer that identifies the number of values this key has.
A long integer that identifies when the key was last modified (if available)
 as 100's of nanoseconds since Jan 1, 1600.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "tuple = QueryInfoKey(key) - Returns information about a key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\n\nThe result is a tuple of 3 items:An integer that identifies the number of sub keys this key has.\nAn integer that identifies the number of values this key has.\nA long integer that identifies when the key was last modified (if available)\n as 100's of nanoseconds since Jan 1, 1600.", 
    "kind": "native_callable"
  }
}

### _winreg.QueryReflectionKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bool = QueryReflectionKey(hkey) - Determines the reflection state for the specified key.
Will generally raise NotImplementedError if executed on a 32-bit Operating System.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bool = QueryReflectionKey(hkey) - Determines the reflection state for the specified key.\nWill generally raise NotImplementedError if executed on a 32-bit Operating System.\n", 
    "kind": "native_callable"
  }
}

### _winreg.QueryValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

string = QueryValue(key, sub_key) - retrieves the unnamed value for a key.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that holds the name of the subkey with which the value
 is associated.  If this parameter is None or empty, the function retrieves
 the value set by the SetValue() method for the key identified by key.
Values in the registry have name, type, and data components. This method
retrieves the data for a key's first value that has a NULL name.
But the underlying API call doesn't return the type, Lame Lame Lame, DONT USE THIS!!!

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "string = QueryValue(key, sub_key) - retrieves the unnamed value for a key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that holds the name of the subkey with which the value\n is associated.  If this parameter is None or empty, the function retrieves\n the value set by the SetValue() method for the key identified by key.\nValues in the registry have name, type, and data components. This method\nretrieves the data for a key's first value that has a NULL name.\nBut the underlying API call doesn't return the type, Lame Lame Lame, DONT USE THIS!!!", 
    "kind": "native_callable"
  }
}

### _winreg.QueryValueEx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

value,type_id = QueryValueEx(key, value_name) - Retrieves the type and data for a specified value name associated with an open registry key.

key is an already open key, or any one of the predefined HKEY_* constants.
value_name is a string indicating the value to query

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "value,type_id = QueryValueEx(key, value_name) - Retrieves the type and data for a specified value name associated with an open registry key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nvalue_name is a string indicating the value to query", 
    "kind": "native_callable"
  }
}

### _winreg.REG_BINARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_CREATED_NEW_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_DWORD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_DWORD_BIG_ENDIAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_DWORD_LITTLE_ENDIAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_EXPAND_SZ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_FULL_RESOURCE_DESCRIPTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_LEGAL_CHANGE_FILTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_LEGAL_OPTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_LINK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_MULTI_SZ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NOTIFY_CHANGE_ATTRIBUTES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NOTIFY_CHANGE_LAST_SET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NOTIFY_CHANGE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NOTIFY_CHANGE_SECURITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_NO_LAZY_FLUSH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPENED_EXISTING_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_BACKUP_RESTORE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_CREATE_LINK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_NON_VOLATILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_OPEN_LINK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_RESERVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_OPTION_VOLATILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_REFRESH_HIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_RESOURCE_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_RESOURCE_REQUIREMENTS_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_SZ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.REG_WHOLE_HIVE_VOLATILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _winreg.SaveKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

SaveKey(key, file_name) - Saves the specified key, and all its subkeys to the specified file.

key is an already open key, or any one of the predefined HKEY_* constants.
file_name is the name of the file to save registry data to.
 This file cannot already exist. If this filename includes an extension,
 it cannot be used on file allocation table (FAT) file systems by the
 LoadKey(), ReplaceKey() or RestoreKey() methods.

If key represents a key on a remote computer, the path described by
file_name is relative to the remote computer.
The caller of this method must possess the SeBackupPrivilege security privilege.
This function passes NULL for security_attributes to the API.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "SaveKey(key, file_name) - Saves the specified key, and all its subkeys to the specified file.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nfile_name is the name of the file to save registry data to.\n This file cannot already exist. If this filename includes an extension,\n it cannot be used on file allocation table (FAT) file systems by the\n LoadKey(), ReplaceKey() or RestoreKey() methods.\n\nIf key represents a key on a remote computer, the path described by\nfile_name is relative to the remote computer.\nThe caller of this method must possess the SeBackupPrivilege security privilege.\nThis function passes NULL for security_attributes to the API.", 
    "kind": "native_callable"
  }
}

### _winreg.SetValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

SetValue(key, sub_key, type, value) - Associates a value with a specified key.

key is an already open key, or any one of the predefined HKEY_* constants.
sub_key is a string that names the subkey with which the value is associated.
type is an integer that specifies the type of the data.  Currently this
 must be REG_SZ, meaning only strings are supported.
value is a string that specifies the new value.

If the key specified by the sub_key parameter does not exist, the SetValue
function creates it.

Value lengths are limited by available memory. Long values (more than
2048 bytes) should be stored as files with the filenames stored in 
the configuration registry.  This helps the registry perform efficiently.

The key identified by the key parameter must have been opened with
KEY_SET_VALUE access.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "SetValue(key, sub_key, type, value) - Associates a value with a specified key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nsub_key is a string that names the subkey with which the value is associated.\ntype is an integer that specifies the type of the data.  Currently this\n must be REG_SZ, meaning only strings are supported.\nvalue is a string that specifies the new value.\n\nIf the key specified by the sub_key parameter does not exist, the SetValue\nfunction creates it.\n\nValue lengths are limited by available memory. Long values (more than\n2048 bytes) should be stored as files with the filenames stored in \nthe configuration registry.  This helps the registry perform efficiently.\n\nThe key identified by the key parameter must have been opened with\nKEY_SET_VALUE access.", 
    "kind": "native_callable"
  }
}

### _winreg.SetValueEx

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

SetValueEx(key, value_name, reserved, type, value) - Stores data in the value field of an open registry key.

key is an already open key, or any one of the predefined HKEY_* constants.
value_name is a string containing the name of the value to set, or None
type is an integer that specifies the type of the data.  This should be one of:
  REG_BINARY -- Binary data in any form.
  REG_DWORD -- A 32-bit number.
  REG_DWORD_LITTLE_ENDIAN -- A 32-bit number in little-endian format.
  REG_DWORD_BIG_ENDIAN -- A 32-bit number in big-endian format.
  REG_EXPAND_SZ -- A null-terminated string that contains unexpanded references
                   to environment variables (for example, %PATH%).
  REG_LINK -- A Unicode symbolic link.
  REG_MULTI_SZ -- A sequence of null-terminated strings, terminated by
                  two null characters.  Note that Python handles this
                  termination automatically.
  REG_NONE -- No defined value type.
  REG_RESOURCE_LIST -- A device-driver resource list.
  REG_SZ -- A null-terminated string.
reserved can be anything - zero is always passed to the API.
value is a string that specifies the new value.

This method can also set additional value and type information for the
specified key.  The key identified by the key parameter must have been
opened with KEY_SET_VALUE access.

To open the key, use the CreateKeyEx() or OpenKeyEx() methods.

Value lengths are limited by available memory. Long values (more than
2048 bytes) should be stored as files with the filenames stored in 
the configuration registry.  This helps the registry perform efficiently.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "SetValueEx(key, value_name, reserved, type, value) - Stores data in the value field of an open registry key.\n\nkey is an already open key, or any one of the predefined HKEY_* constants.\nvalue_name is a string containing the name of the value to set, or None\ntype is an integer that specifies the type of the data.  This should be one of:\n  REG_BINARY -- Binary data in any form.\n  REG_DWORD -- A 32-bit number.\n  REG_DWORD_LITTLE_ENDIAN -- A 32-bit number in little-endian format.\n  REG_DWORD_BIG_ENDIAN -- A 32-bit number in big-endian format.\n  REG_EXPAND_SZ -- A null-terminated string that contains unexpanded references\n                   to environment variables (for example, %PATH%).\n  REG_LINK -- A Unicode symbolic link.\n  REG_MULTI_SZ -- A sequence of null-terminated strings, terminated by\n                  two null characters.  Note that Python handles this\n                  termination automatically.\n  REG_NONE -- No defined value type.\n  REG_RESOURCE_LIST -- A device-driver resource list.\n  REG_SZ -- A null-terminated string.\nreserved can be anything - zero is always passed to the API.\nvalue is a string that specifies the new value.\n\nThis method can also set additional value and type information for the\nspecified key.  The key identified by the key parameter must have been\nopened with KEY_SET_VALUE access.\n\nTo open the key, use the CreateKeyEx() or OpenKeyEx() methods.\n\nValue lengths are limited by available memory. Long values (more than\n2048 bytes) should be stored as files with the filenames stored in \nthe configuration registry.  This helps the registry perform efficiently.", 
    "kind": "native_callable"
  }
}

### _winreg.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MS-Windows OS system call failed.

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror", 
    "winerror"
  ], 
  "bases": [
    "exceptions.OSError"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _winreg.HKEYType — INHERITS → __builtin__.object (Runtime class __bases__)
- _winreg.error — INHERITS → exceptions.OSError (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:56Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 2 relationships.
