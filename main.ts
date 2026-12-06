// Entry point for news-image-20261206 (Node 22, standard library only).
//
// The entry image is entry.png beside this file: a 1024x1024 JPEG
// (the gate reads the format from the first bytes, whatever the name says)
// summing up the world news of Sunday 6 December 2026 in three panels:
// Bitcoin sinking to $43,000, House Democrats clinching 258 seats,
// and the Fort Hood firing-squad execution carried out on Saturday.
// The program copies it to /output/entry.png, byte-identical on every
// run: no network, no clock, no randomness.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// The picture is validated against the gate's limits BEFORE anything is
// written, and a run that would hand the gate a refused or truncated file
// fails loudly (exit 1) instead of silently writing it: a bad image must
// never reach /output. The copy is also verified byte-for-byte in size
// after it lands, and the output directory is created when it does not
// exist yet.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// The gate's limits (RULES.txt): at most 1 MiB, at most 1024x1024 pixels.
// Validate first: a picture past any limit is refused here, before any
// file is written, so /output never holds an entry the gate rejects.
const refusals = pictureRefusals(src, { max_bytes: 1048576, max_width: 1024, max_height: 1024 });
if (refusals.length > 0) {
  for (const line of refusals) console.error(line);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
const dest = join(outDir, 'entry.png');
copyFileSync(src, dest);

// Verify the copy landed whole: its size must equal the source's, so a
// truncated or partial write is caught here instead of reaching the gate.
const copiedBytes = statSync(dest).size;
const sourceBytes = statSync(src).size;
if (copiedBytes !== sourceBytes) {
  console.error(`main.ts: copied ${copiedBytes} bytes of ${sourceBytes} — refusing to leave a partial entry.png`);
  process.exit(1);
}
console.log('wrote', dest);

/**
 * Each gate limit the picture at `file` is past, one line each, under a
 * line naming it: its bytes (`picture cap:`), its pixel size from the
 * PNG's IHDR or the JPEG's frame header, or no PNG or JPEG at all
 * (`picture:`); none when it is within them.
 */
function pictureRefusals(file: URL, limits: { max_bytes: number; max_width: number; max_height: number }): string[] {
  const n = (v: number): string => v.toLocaleString('en-US');
  const fd = openSync(file, 'r');
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf('/') + 1);
  const size = pictureSize(head);
  const found: string[] = [];
  if (bytes > limits.max_bytes) found.push(`picture cap: ${name} is ${n(bytes)} bytes (max ${n(limits.max_bytes)})`);
  if (size === null) found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read (by its first bytes, whatever its name says)`);
  else if (size.width > limits.max_width || size.height > limits.max_height) found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.max_width}x${limits.max_height})`);
  else if (size.width < 1 || size.height < 1) found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (min 1x1)`);
  if (found.length === 0) return [];
  const facts = size === null ? `${n(bytes)} bytes` : `${n(bytes)} bytes, ${size.width}x${size.height} pixels`;
  return [`main.ts: copied ${name} (${facts}), but the gate refuses it (${found.length === 1 ? '1 reason' : `${found.length} reasons`}):`, ...found.map((line) => `  ${line}`)];
}

/** A PNG's or a JPEG's width and height in pixels from its first bytes, or null when it is neither. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') return { width: u32(16), height: u32(20) };
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  // A JPEG: its segments walked to the first frame header (SOF0 to SOF15 but DHT, JPG and DAC).
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { width: u16(at + 7), height: u16(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
