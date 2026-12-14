# -*- coding: utf-8 -*-
"""
Standalone DirectDraw Surface (DDS) container worker.
Python 2.7 / 3.x compatible; standard library only; no GUI or image codec dependency.

The worker parses and validates the DDS/DX10 headers and preserves the complete
original file as base64 in typed JSON. It deliberately does not decode or
recompress pixel blocks: unknown FourCC/DXGI formats remain lossless and opaque.
"""
from __future__ import print_function
import os
import sys
import io
import json
import base64
import struct
import hashlib
import traceback

FORMAT_NAME = "BigWorldDDSResource"
FORMAT_VERSION = 1
EXPECTED_EXTENSION = ".dds"
DDS_MAGIC = b"DDS "
DDS_HEADER_SIZE = 124
DDS_PIXEL_FORMAT_SIZE = 32
DX10_HEADER_SIZE = 20
MAX_FILE_SIZE = 2 * 1024 * 1024 * 1024
MAX_DIMENSION = 131072

DDSD_FLAGS = {
    0x1: "CAPS", 0x2: "HEIGHT", 0x4: "WIDTH", 0x8: "PITCH",
    0x1000: "PIXELFORMAT", 0x20000: "MIPMAPCOUNT",
    0x80000: "LINEARSIZE", 0x800000: "DEPTH"
}
DDPF_FLAGS = {
    0x1: "ALPHAPIXELS", 0x2: "ALPHA", 0x4: "FOURCC",
    0x40: "RGB", 0x200: "YUV", 0x20000: "LUMINANCE"
}
DDSCAPS_FLAGS = {
    0x8: "COMPLEX", 0x1000: "TEXTURE", 0x400000: "MIPMAP"
}

def _text(value):
    try:
        if isinstance(value, bytes):
            return value.decode("ascii", "replace")
    except Exception:
        pass
    try:
        return unicode(value)
    except NameError:
        return str(value)

def _fourcc(raw):
    return raw.decode("ascii", "replace").rstrip("\x00")

def _flags(value, mapping):
    return [name for bit, name in sorted(mapping.items()) if value & bit]

def parse_dds(data):
    if len(data) < 4:
        raise ValueError("DDS file is shorter than the magic signature")
    if data[:4] != DDS_MAGIC:
        raise ValueError("Invalid DDS magic; expected 'DDS '")
    if len(data) < 128:
        raise ValueError("DDS file is truncated before the complete 128-byte header")

    values = struct.unpack_from("<31I", data, 4)
    header_size = values[0]
    if header_size != DDS_HEADER_SIZE:
        raise ValueError("Invalid DDS_HEADER.dwSize: %d (expected 124)" % header_size)

    flags, height, width, pitch_or_linear, depth, mip_count = values[1:7]
    reserved = list(values[7:18])
    pf_size, pf_flags, pf_fourcc, rgb_bits, r_mask, g_mask, b_mask, a_mask = values[18:26]
    caps, caps2, caps3, caps4, reserved2 = values[26:31]
    if pf_size != DDS_PIXEL_FORMAT_SIZE:
        raise ValueError("Invalid DDS_PIXELFORMAT.dwSize: %d (expected 32)" % pf_size)

    fourcc_bytes = struct.pack("<I", pf_fourcc)
    fourcc = _fourcc(fourcc_bytes)
    data_offset = 128
    dx10 = None
    if pf_flags & 0x4 and fourcc == "DX10":
        if len(data) < 148:
            raise ValueError("DDS DX10 header is truncated")
        dxgi_format, resource_dimension, misc_flag, array_size, misc_flags2 = struct.unpack_from("<5I", data, 128)
        dx10 = {
            "dxgi_format": dxgi_format,
            "resource_dimension": resource_dimension,
            "misc_flag": misc_flag,
            "array_size": array_size,
            "misc_flags2": misc_flags2
        }
        data_offset = 148

    return {
        "header_size": header_size,
        "flags": flags,
        "flags_names": _flags(flags, DDSD_FLAGS),
        "height": height,
        "width": width,
        "pitch_or_linear_size": pitch_or_linear,
        "depth": depth,
        "mipmap_count": mip_count,
        "reserved1": reserved,
        "pixel_format": {
            "size": pf_size,
            "flags": pf_flags,
            "flags_names": _flags(pf_flags, DDPF_FLAGS),
            "fourcc": fourcc,
            "rgb_bit_count": rgb_bits,
            "r_bit_mask": r_mask,
            "g_bit_mask": g_mask,
            "b_bit_mask": b_mask,
            "a_bit_mask": a_mask
        },
        "caps": caps,
        "caps_names": _flags(caps, DDSCAPS_FLAGS),
        "caps2": caps2,
        "caps3": caps3,
        "caps4": caps4,
        "reserved2": reserved2,
        "dx10": dx10,
        "data_offset": data_offset,
        "payload_size": len(data) - data_offset,
        "file_size": len(data)
    }

def validate_bytes(data):
    if len(data) > MAX_FILE_SIZE:
        raise ValueError("DDS file exceeds the 2 GiB safety limit")
    header = parse_dds(data)
    warnings = []
    if header["width"] <= 0 or header["height"] <= 0:
        raise ValueError("DDS width and height must be greater than zero")
    if header["width"] > MAX_DIMENSION or header["height"] > MAX_DIMENSION:
        raise ValueError("DDS dimensions exceed the safety limit")
    if header["depth"] > MAX_DIMENSION:
        raise ValueError("DDS depth exceeds the safety limit")
    if header["pixel_format"]["flags"] & 0x4 and not header["pixel_format"]["fourcc"]:
        warnings.append("FOURCC pixel format flag is set but the code is empty")
    if header["dx10"] is not None and header["dx10"]["array_size"] == 0:
        warnings.append("DX10 array_size is zero")
    if header["payload_size"] == 0:
        warnings.append("DDS contains a valid header but no pixel payload")
    return header, warnings

def read_dds(path):
    if not path or not os.path.isfile(path):
        raise ValueError("DDS input file does not exist")
    if os.path.splitext(path)[1].lower() != EXPECTED_EXTENSION:
        raise ValueError("DDS worker accepts only .dds files")
    size = os.path.getsize(path)
    if size > MAX_FILE_SIZE:
        raise ValueError("DDS file exceeds the 2 GiB safety limit")
    with open(path, "rb") as handle:
        data = handle.read()
    header, warnings = validate_bytes(data)
    return data, header, warnings

def make_document(data, header):
    return {
        "format": FORMAT_NAME,
        "version": FORMAT_VERSION,
        "resource_extension": EXPECTED_EXTENSION,
        "encoding": "base64",
        "preservation": "complete_original_file",
        "header": header,
        "original_data_base64": base64.b64encode(data).decode("ascii"),
        "sha256": hashlib.sha256(data).hexdigest()
    }

def validate_document(document):
    if not isinstance(document, dict) or document.get("format") != FORMAT_NAME:
        raise ValueError("Not a %s document" % FORMAT_NAME)
    if document.get("version") != FORMAT_VERSION:
        raise ValueError("Unsupported DDS JSON version")
    encoded = document.get("original_data_base64")
    if not isinstance(encoded, (str, bytes)):
        raise ValueError("DDS JSON is missing original_data_base64")
    try:
        data = base64.b64decode(encoded)
    except Exception as exc:
        raise ValueError("Invalid DDS base64 payload: %s" % exc)
    header, warnings = validate_bytes(data)
    stored_hash = document.get("sha256")
    actual_hash = hashlib.sha256(data).hexdigest()
    if stored_hash and stored_hash != actual_hash:
        raise ValueError("DDS JSON payload SHA-256 does not match")
    return {"header": header, "warnings": warnings,
            "file_size": len(data), "sha256": actual_hash, "data": data}

def _write_json(path, document):
    folder = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(folder):
        os.makedirs(folder)
    payload = json.dumps(
        document, ensure_ascii=True, indent=2, sort_keys=True).encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
        handle.write(b"\\n")

def _read_json(path):
    with io.open(path, "r", encoding="utf-8-sig") as handle:
        return json.load(handle)

def run_worker(request):
    operation = str(request.get("operation", "analyze")).lower()
    source = request.get("input_path") or request.get("source_path")
    output = request.get("output_path") or request.get("destination_path")
    result = {"status": "error", "operation": operation, "source_path": source,
              "result_path": None, "error_code": None, "warnings": [], "details": {}}
    try:
        if operation in ("check", "validate", "analyze") and source and os.path.splitext(source)[1].lower() == ".json":
            document = _read_json(source)
            checked = validate_document(document)
            result["warnings"] = checked["warnings"]
            result["details"] = {"header": checked["header"],
                                 "file_size": checked["file_size"],
                                 "sha256": checked["sha256"],
                                 "typed_json": True}
            result["status"] = "success"
            return result
        if operation in ("decode", "check", "validate", "analyze", "roundtrip"):
            data, header, warnings = read_dds(source)
            result["warnings"] = warnings
            result["details"] = {"header": header, "file_size": len(data),
                                 "sha256": hashlib.sha256(data).hexdigest()}
            if operation == "decode":
                if not output:
                    raise ValueError("decode requires output_path for typed JSON")
                _write_json(output, make_document(data, header))
                result["result_path"] = output
            elif operation == "roundtrip":
                if not output:
                    raise ValueError("roundtrip requires output_path")
                document = make_document(data, header)
                restored = validate_document(document)["data"]
                folder = os.path.dirname(os.path.abspath(output))
                if not os.path.isdir(folder):
                    os.makedirs(folder)
                with open(output, "wb") as handle:
                    handle.write(restored)
                result["result_path"] = output
                result["details"]["byte_identical_to_source"] = (restored == data)
                if restored != data:
                    raise ValueError("DDS roundtrip changed original bytes")
            result["status"] = "success"
        elif operation == "encode":
            if not source or not os.path.isfile(source):
                raise ValueError("DDS encode input JSON does not exist")
            if not output:
                raise ValueError("encode requires output_path")
            document = _read_json(source)
            checked = validate_document(document)
            folder = os.path.dirname(os.path.abspath(output))
            if not os.path.isdir(folder):
                os.makedirs(folder)
            with open(output, "wb") as handle:
                handle.write(checked["data"])
            result["result_path"] = output
            result["details"] = {"header": checked["header"],
                                 "file_size": checked["file_size"],
                                 "sha256": checked["sha256"]}
            result["warnings"] = checked["warnings"]
            result["status"] = "success"
        else:
            raise ValueError("Unsupported DDS operation: %s" % operation)
    except Exception as exc:
        result["error_code"] = "DDS_WORKER_ERROR"
        result["error"] = _text(exc)
        result["traceback"] = traceback.format_exc()
    return result

def _stdio():
    raw = sys.stdin.read()
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", "replace")
    try:
        request = json.loads(raw)
        response = run_worker(request)
    except Exception as exc:
        response = {"status": "error", "error_code": "DDS_REQUEST_ERROR",
                    "error": _text(exc)}
    sys.stdout.write(json.dumps(response, ensure_ascii=True) + "\n")
    sys.stdout.flush()
    return 0 if response.get("status") == "success" else 1

def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    # The dispatcher sends a single JSON request over stdin. Handle this mode
    # before argparse, because positional CLI arguments are not used in stdio.
    if "--stdio" in argv:
        return _stdio()
    import argparse
    parser = argparse.ArgumentParser(description="BigWorld DDS resource worker")
    parser.add_argument("operation", choices=("decode", "encode", "check", "validate", "analyze", "roundtrip"))
    parser.add_argument("input")
    parser.add_argument("output", nargs="?")
    parser.add_argument("--stdio", action="store_true")
    args = parser.parse_args(argv)
    response = run_worker({"operation": args.operation, "input_path": args.input,
                           "output_path": args.output})
    print(json.dumps(response, ensure_ascii=True, indent=2))
    return 0 if response.get("status") == "success" else 1

if __name__ == "__main__":
    sys.exit(main())
