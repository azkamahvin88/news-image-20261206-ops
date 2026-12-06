// news-image-20261206-ops — entry publisher.
//
// Copies the committed `entry.png` (1024x1024, at most 1 MiB) into the
// directory named by the MAKEFUN_OUTPUT_DIR environment variable, as
// `entry.png`, and verifies the copy is byte-identical to the source.
//
// No network, no clock, no randomness, no command-line arguments.
// Only Node.js built-in modules are used.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES: number = 1024 * 1024;
const EXPECTED_WIDTH: number = 1024;
const EXPECTED_HEIGHT: number = 1024;
const PNG_SIGNATURE: readonly number[] = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function sha256Hex(buffer: Buffer): string {
  return createHash("sha256").update(buffer).digest("hex");
}

// Read the width and height out of the PNG IHDR chunk by hand:
// 8-byte signature, then a 4-byte length, the 4-byte "IHDR" type,
// then width (4 bytes, big-endian) and height (4 bytes, big-endian).
function readPngDimensions(buffer: Buffer): { width: number; height: number } {
  if (buffer.length < 33) {
    fail("entry.png is too short to be a valid PNG file");
  }
  for (let i = 0; i < PNG_SIGNATURE.length; i++) {
    if (buffer[i] !== PNG_SIGNATURE[i]) {
      fail("entry.png does not start with the PNG signature");
    }
  }
  const chunkType: string = buffer.subarray(12, 16).toString("ascii");
  if (chunkType !== "IHDR") {
    fail(`entry.png has unexpected first chunk "${chunkType}", expected "IHDR"`);
  }
  const width: number = buffer.readUInt32BE(16);
  const height: number = buffer.readUInt32BE(20);
  return { width, height };
}

function main(): void {
  const outputDir: string | undefined = process.env.MAKEFUN_OUTPUT_DIR;
  if (outputDir === undefined || outputDir.trim() === "") {
    fail("MAKEFUN_OUTPUT_DIR is not set");
  }

  const here: string = dirname(fileURLToPath(import.meta.url));
  const sourcePath: string = resolve(here, "entry.png");
  if (!existsSync(sourcePath)) {
    fail(`source file not found: ${sourcePath}`);
  }

  const sourceStat = statSync(sourcePath);
  if (!sourceStat.isFile()) {
    fail(`source is not a regular file: ${sourcePath}`);
  }
  if (sourceStat.size > MAX_BYTES) {
    fail(
      `entry.png is ${sourceStat.size} bytes, over the ${MAX_BYTES} byte limit`,
    );
  }

  const sourceBytes: Buffer = readFileSync(sourcePath);
  if (sourceBytes.length !== sourceStat.size) {
    fail("entry.png changed size while being read");
  }
  const { width, height } = readPngDimensions(sourceBytes);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    fail(
      `entry.png is ${width}x${height}, expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
    );
  }

  const destinationDir: string = resolve(outputDir);
  mkdirSync(destinationDir, { recursive: true });
  const destinationPath: string = join(destinationDir, "entry.png");
  copyFileSync(sourcePath, destinationPath);

  const copiedBytes: Buffer = readFileSync(destinationPath);
  if (sha256Hex(copiedBytes) !== sha256Hex(sourceBytes)) {
    fail("copied entry.png is not byte-identical to the source");
  }

  console.log(`copied entry.png (${sourceBytes.length} bytes, ${width}x${height}) to ${destinationPath}`);
}

main();
