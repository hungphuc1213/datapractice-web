// sandboxes/excel/functions.mjs
// Function names the Excel engine (Univer formula engine) can evaluate, as a JSON array (used by
// validate_problems.py to check checker.required_functions, and by authors before writing a topic):
//   node sandboxes/excel/functions.mjs                    -> ["ABS", "ACCRINT", ...]
//   node sandboxes/excel/functions.mjs XLOOKUP UNIQUE     -> {"supported": [...], "missing": [...]}
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { LifecycleService, LifecycleStages, LocaleType, LogLevel, Univer } = require("@univerjs/core");
const { IFunctionService, UniverFormulaEnginePlugin } = require("@univerjs/engine-formula");

const univer = new Univer({ locale: LocaleType.EN_US, logLevel: LogLevel.SILENT });
univer.registerPlugin(UniverFormulaEnginePlugin);
// Built-in functions are registered when the engine reaches the Ready stage (normally: first workbook).
const injector = univer.__getInjector();
injector.get(LifecycleService).stage = LifecycleStages.Ready;
await new Promise((resolve) => setTimeout(resolve, 50));
const service = injector.get(IFunctionService);
const names = [...service.getExecutors().keys()].map((n) => String(n).toUpperCase()).sort();
const wanted = process.argv.slice(2).map((n) => n.toUpperCase());
if (wanted.length === 0) {
  process.stdout.write(JSON.stringify(names));
} else {
  const set = new Set(names);
  process.stdout.write(
    JSON.stringify({ supported: wanted.filter((n) => set.has(n)), missing: wanted.filter((n) => !set.has(n)) }),
  );
}
univer.dispose();
process.exit(0);
