// GoBull.ai waitlist quote entry for make.fun.
// The entry itself is the public X post named in POST.json; this program
// copies that file to the output directory for the grader to read.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(botDir, "POST.json"), join(outputDir, "POST.json"));
console.log("POST.json copied to output");
