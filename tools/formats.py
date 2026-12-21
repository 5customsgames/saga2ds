"""Verified binary parsers and byte-exact rebuilders for SaGa 2 DS text formats."""
from __future__ import annotations

import struct
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# DNGC (26 files: data/chara, event, field, item, script/*.bin)
# Layout:
#   0x00: b"DNGC" (4B)
#   0x04: uint32 count
#   0x08: uint32 offsets[count]   (absolute offsets from file start)
#   Each entry [i] occupies offsets[i] .. offsets[i+1] (or EOF).
#   Inside each entry: exactly 2 length-prefixed NUL-terminated strings:
#     uint16 byte_len (includes trailing 0x00)
#     bytes[byte_len]
#     optional 1 byte 0x00 padding if byte_len is odd (2-byte aligned)
# ---------------------------------------------------------------------------

@dataclass
class DngcEntry:
    index: int
    offset: int
    pointer_offset: int
    strings: list[bytes]  # raw bytes WITHOUT trailing NUL
    raw_tail: bytes = b""


def parse_dngc(data: bytes) -> list[DngcEntry]:
    if data[:4] != b"DNGC":
        raise ValueError(f"Invalid DNGC magic: {data[:4]!r}")
    count = struct.unpack_from("<I", data, 4)[0]
    offsets = list(struct.unpack_from(f"<{count}I", data, 8))
    entries: list[DngcEntry] = []
    for i in range(count):
        start = offsets[i]
        end = offsets[i + 1] if i + 1 < count else len(data)
        raw = data[start:end]
        pos = 0
        strs: list[bytes] = []
        while pos + 2 <= len(raw):
            ln = struct.unpack_from("<H", raw, pos)[0]
            if ln == 0 or pos + 2 + ln > len(raw):
                break
            chunk = raw[pos + 2 : pos + 2 + ln]
            if chunk[-1:] != b"\x00":
                break
            step = 2 + ln + (ln % 2)
            if pos + step > len(raw):
                break
            strs.append(chunk[:-1])
            pos += step
        entries.append(
            DngcEntry(
                index=i,
                offset=start,
                pointer_offset=8 + i * 4,
                strings=strs,
                raw_tail=raw[pos:],
            )
        )
    return entries


def build_dngc(entries: list[DngcEntry]) -> bytes:
    count = len(entries)
    header_size = 8 + count * 4
    body = bytearray()
    offsets: list[int] = []
    for e in entries:
        offsets.append(header_size + len(body))
        for s in e.strings:
            payload = s + b"\x00"
            ln = len(payload)
            body += struct.pack("<H", ln)
            body += payload
            if ln % 2 == 1:
                body += b"\x00"
        body += e.raw_tail
    out = bytearray()
    out += b"DNGC"
    out += struct.pack("<I", count)
    out += struct.pack(f"<{count}I", *offsets)
    out += body
    return bytes(out)


# ---------------------------------------------------------------------------
# DMST (38 files: data/msg/*.mst)
# Layout:
#   0x00: b"DMST" (4B)
#   0x04: uint32 block_count
#   0x08: uint32 block_offsets[block_count]  (absolute from file start)
#   Each block:
#     +0x00: uint32 sub_count
#     +0x04: sub_count pairs of (uint32 rel_off_from_blk_plus_4, uint32 byte_len)
#     Followed by raw string bytes (no NUL terminator; exact length byte_len).
# ---------------------------------------------------------------------------

@dataclass
class DmstString:
    sub_index: int
    offset: int          # absolute file offset
    pointer_offset: int  # absolute file offset of (rel_off, len) pair
    raw: bytes


@dataclass
class DmstBlock:
    block_index: int
    offset: int
    pointer_offset: int
    strings: list[DmstString]


def parse_dmst(data: bytes) -> list[DmstBlock]:
    if data[:4] != b"DMST":
        raise ValueError(f"Invalid DMST magic: {data[:4]!r}")
    count = struct.unpack_from("<I", data, 4)[0]
    offsets = list(struct.unpack_from(f"<{count}I", data, 8))
    blocks: list[DmstBlock] = []
    for i in range(count):
        b_start = offsets[i]
        b_end = offsets[i + 1] if i + 1 < count else len(data)
        blk = data[b_start:b_end]
        sub_cnt = struct.unpack_from("<I", blk, 0)[0]
        strings: list[DmstString] = []
        for j in range(sub_cnt):
            rel_off, ln = struct.unpack_from("<II", blk, 4 + j * 8)
            s_start = 4 + rel_off
            s_end = s_start + ln
            if s_end > len(blk):
                raise ValueError(f"DMST block {i} sub {j} OOB: {s_end} > {len(blk)}")
            strings.append(
                DmstString(
                    sub_index=j,
                    offset=b_start + s_start,
                    pointer_offset=b_start + 4 + j * 8,
                    raw=blk[s_start:s_end],
                )
            )
        blocks.append(
            DmstBlock(
                block_index=i,
                offset=b_start,
                pointer_offset=8 + i * 4,
                strings=strings,
            )
        )
    return blocks


def build_dmst(blocks: list[DmstBlock]) -> bytes:
    count = len(blocks)
    header_size = 8 + count * 4
    body = bytearray()
    offsets: list[int] = []
    for blk in blocks:
        offsets.append(header_size + len(body))
        sub_cnt = len(blk.strings)
        table_size = sub_cnt * 8  # relative to blk+4
        str_blob = bytearray()
        pairs: list[tuple[int, int]] = []
        for s in blk.strings:
            rel_off = table_size + len(str_blob)
            pairs.append((rel_off, len(s.raw)))
            str_blob += s.raw
        body += struct.pack("<I", sub_cnt)
        for ro, ln in pairs:
            body += struct.pack("<II", ro, ln)
        body += str_blob
    out = bytearray()
    out += b"DMST"
    out += struct.pack("<I", count)
    out += struct.pack(f"<{count}I", *offsets)
    out += body
    return bytes(out)


# ---------------------------------------------------------------------------
# MSB (6 files: data/msg/*.msb)
# Identical to a single DMST block:
#   0x00: uint32 count
#   0x04: count pairs of (uint32 rel_off_from_4, uint32 byte_len)
# ---------------------------------------------------------------------------

@dataclass
class MsbString:
    index: int
    offset: int
    pointer_offset: int
    raw: bytes


def parse_msb(data: bytes) -> list[MsbString]:
    count = struct.unpack_from("<I", data, 0)[0]
    if 4 + count * 8 > len(data):
        raise ValueError(f"Invalid MSB count={count} for size={len(data)}")
    out: list[MsbString] = []
    for i in range(count):
        rel_off, ln = struct.unpack_from("<II", data, 4 + i * 8)
        s_start = 4 + rel_off
        s_end = s_start + ln
        if s_end > len(data):
            raise ValueError(f"MSB entry {i} OOB: {s_end} > {len(data)}")
        out.append(MsbString(index=i, offset=s_start, pointer_offset=4 + i * 8, raw=data[s_start:s_end]))
    return out


def build_msb(entries: list[MsbString]) -> bytes:
    count = len(entries)
    table_size = count * 8
    blob = bytearray()
    pairs: list[tuple[int, int]] = []
    for e in entries:
        pairs.append((table_size + len(blob), len(e.raw)))
        blob += e.raw
    out = bytearray()
    out += struct.pack("<I", count)
    for ro, ln in pairs:
        out += struct.pack("<II", ro, ln)
    out += blob
    return bytes(out)


# ---------------------------------------------------------------------------
# DCPB (578 files: data/script/**/*.scripb)
# Layout:
#   0x00: b"DCPB" (4B)
#   0x04: uint32 bytecode_size
#   0x08: bytecode[bytecode_size]
#   0x08 + bytecode_size: optional string pool (identical layout to MSB!)
# ---------------------------------------------------------------------------

@dataclass
class DcpbFile:
    bytecode: bytes
    strings: list[MsbString]  # offsets relative to start of file
    pool_offset: int


def parse_dcpb(data: bytes) -> DcpbFile:
    if data[:4] != b"DCPB":
        raise ValueError(f"Invalid DCPB magic: {data[:4]!r}")
    bc_size = struct.unpack_from("<I", data, 4)[0]
    pool_off = 8 + bc_size
    if pool_off > len(data):
        raise ValueError(f"DCPB bytecode OOB: {pool_off} > {len(data)}")
    bytecode = data[8:pool_off]
    pool = data[pool_off:]
    if not pool:
        return DcpbFile(bytecode=bytecode, strings=[], pool_offset=pool_off)
    raw_strs = parse_msb(pool)
    strs = [
        MsbString(
            index=s.index,
            offset=pool_off + s.offset,
            pointer_offset=pool_off + s.pointer_offset,
            raw=s.raw,
        )
        for s in raw_strs
    ]
    return DcpbFile(bytecode=bytecode, strings=strs, pool_offset=pool_off)


def build_dcpb(dcpb: DcpbFile) -> bytes:
    out = bytearray()
    out += b"DCPB"
    out += struct.pack("<I", len(dcpb.bytecode))
    out += dcpb.bytecode
    if dcpb.strings:
        out += build_msb(dcpb.strings)
    return bytes(out)


# ---------------------------------------------------------------------------
# BIN\x00 fixed-width string record tables
# (data/sound/sound_musicbox.bin, data/chara/meatdic_race.bin)
# Layout:
#   0x00: b"BIN\x00" (4B)
#   0x04: uint32 payload_size
#   0x08: uint32 count
#   0x0C: uint32 record_size
#   0x10: uint32 hdr_size (0x14)
#   0x14: uint32 offsets[count]   (absolute offsets; each record has 4B prefix)
# ---------------------------------------------------------------------------

@dataclass
class BinTableRecord:
    index: int
    offset: int
    pointer_offset: int
    prefix: bytes
    text_bytes: bytes   # NUL-stripped
    suffix: bytes       # trailing fixed bytes after text field (e.g. model ID in meatdic_race.bin)
    text_field_len: int # max byte capacity INCLUDING at least 1 NUL


@dataclass
class BinTableFile:
    record_size: int
    hdr_size: int
    header_extra: bytes
    records: list[BinTableRecord]
    inter_record_pads: list[bytes]


def parse_bin_table(data: bytes, prefix_len: int, text_field_len: int) -> BinTableFile:
    if data[:4] != b"BIN\x00":
        raise ValueError(f"Invalid BIN magic: {data[:4]!r}")
    _payload_sz, count, rec_sz, hdr_sz = struct.unpack_from("<IIII", data, 4)
    offsets = list(struct.unpack_from(f"<{count}I", data, hdr_sz))
    hdr_extra = data[hdr_sz + count * 4 : offsets[0]] if count else b""
    records: list[BinTableRecord] = []
    pads: list[bytes] = []
    for i in range(count):
        o = offsets[i]
        rec = data[o : o + rec_sz]
        prefix = rec[:prefix_len]
        field = rec[prefix_len : prefix_len + text_field_len]
        suffix = rec[prefix_len + text_field_len :]
        nul = field.find(b"\x00")
        txt = field if nul == -1 else field[:nul]
        records.append(
            BinTableRecord(
                index=i,
                offset=o + prefix_len,
                pointer_offset=hdr_sz + i * 4,
                prefix=prefix,
                text_bytes=txt,
                suffix=suffix,
                text_field_len=text_field_len,
            )
        )
        next_o = offsets[i + 1] if i + 1 < count else len(data)
        pads.append(data[o + rec_sz : next_o])
    return BinTableFile(
        record_size=rec_sz,
        hdr_size=hdr_sz,
        header_extra=hdr_extra,
        records=records,
        inter_record_pads=pads,
    )


def build_bin_table(tbl: BinTableFile) -> bytes:
    count = len(tbl.records)
    base_off = tbl.hdr_size + count * 4 + len(tbl.header_extra)
    offsets: list[int] = []
    body = bytearray()
    for i, r in enumerate(tbl.records):
        offsets.append(base_off + len(body))
        if len(r.text_bytes) >= r.text_field_len:
            raise ValueError(
                f"BIN record {i} text too long: {len(r.text_bytes)} >= {r.text_field_len} ({r.text_bytes!r})"
            )
        field = r.text_bytes + b"\x00" * (r.text_field_len - len(r.text_bytes))
        rec = r.prefix + field + r.suffix
        if len(rec) != tbl.record_size:
            raise ValueError(f"BIN record {i} size mismatch: {len(rec)} != {tbl.record_size}")
        body += rec
        body += tbl.inter_record_pads[i]
    out = bytearray()
    out += b"BIN\x00"
    out += struct.pack("<IIII", len(body) + count * 4 + tbl.hdr_size + len(tbl.header_extra), count, tbl.record_size, tbl.hdr_size)
    out += struct.pack(f"<{count}I", *offsets)
    out += tbl.header_extra
    out += body
    # Note: verify payload_size matches exact file size convention (in JP files payload_size == file_size)
    return bytes(out)
