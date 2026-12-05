// The World Today — 5 December 2026 (Node 22, standard library only).
// The entry image sits beside this file; the program copies it to /output.
import { copyFileSync } from "node:fs";
import { join } from "node:path";

copyFileSync(new URL("./entry.png", import.meta.url), join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png"));
